# Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model

## Resumen

Este repositorio no contiene un modelo entrenado por Xylolabs, sino un paquete de despliegue (`tt-model`) que permite ejecutar el modelo NVIDIA Nemotron-3-Nano-30B-A3B sobre aceleradores Tenstorrent Blackhole, concretamente en una tarjeta P150. El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA, con 30.000 millones de parametros totales de los que solo una fraccion (3.000 millones, segun la nomenclatura A3B) se activan por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor.

El paquete integra `tensix-runner` y `tensix-kernels` sobre `ttnn==0.83.0` y expone el modelo mediante un servidor HTTP compatible con la API de OpenAI, de modo que cualquier cliente que hable el protocolo de OpenAI puede consumirlo sin cambios. Los pesos no se almacenan en este repositorio: se cargan directamente desde `Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix`, en formato bfp4, lo que es coherente con las limitaciones de memoria del hardware Blackhole (32 GB de GDDR6).

La relevancia de esta ficha radica en que documenta una via de despliegue alternativa a las GPU de NVIDIA, orientada a hardware de inferencia dedicado de Tenstorrent. Es un caso de interes para equipos que evaluan alternativas de silicio para servir modelos MoE de tamano medio con un consumo energetico medido de 59,2 W y 0,510 J/token en el perfil publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con componentes Mamba2, segun los tags del repositorio |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | 3.000 millones (3B, segun nomenclatura A3B) |
| Longitud de contexto | 4.224 tokens por defecto (ajustable con `--max-seq` dentro de los 32 GB GDDR6) |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits) para los pesos en el bundle Tenstorrent; el modelo base upstream esta en BF16 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license (pesos); scripts y servidor Apache-2.0 |
| Formato de pesos | bfp4 empaquetado para Tenstorrent; el modelo base upstream en BF16 (safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 30B parametros totales y 3B activos por token. Los tags del repositorio incluyen `mamba2`, lo que sugiere la presencia de capas de espacio de estados (SSM) hibridas junto a la atencion clasica, aunque la model card no detalla la proporcion ni la disposicion exacta de estas capas. La naturaleza MoE implica que cada token activa solo un subconjunto de expertos, lo que explica la diferencia entre parametros totales y activos y reduce el coste de decodificacion.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La model card se centra en el aspecto de despliegue y no en el entrenamiento. La innovacion tecnica destacable de este repositorio es el propio pipeline de ejecucion: kernels Tensix compilados para `ttnn 0.83.0`, decodificacion trazada (traced decode) con MTP desactivado por defecto, y empaquetado de caches MoE en el primer arranque. El bundle incluye un `install.sh` que instala SFPI 7.96.0 en el entorno virtual si la toolchain del host difiere.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy por defecto en dispositivo.
- Razonamiento y generacion de codigo, heredados del modelo base Nemotron-3-Nano-30B-A3B de NVIDIA (capacidades no detalladas en esta model card).
- Soporte de tool calling: el quickstart incluye `tt-model check --tools`, lo que confirma que el servidor expone y valida el uso de herramientas.
- Servidor HTTP compatible con la API de OpenAI, lo que habilita integracion con clientes y frameworks existentes.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de hardware Tenstorrent en laboratorio: el bundle permite medir TTFT, throughput de prefill y decode sobre una P150 real con telemetria de potencia a 4 Hz, util para comparar silicio alternativo frente a GPU convencionales antes de comprometer compras.
- Prototipado de asistentes conversacionales con API OpenAI: al exponer un endpoint compatible, se puede apuntar un cliente existente (SDK de OpenAI, LangChain, etc.) al puerto 20000 sin reescribir codigo, lo que acelera la validacion funcional sobre hardware no NVIDIA.
- Inferencia de un modelo MoE de 30B en un unico chip con 32 GB: la cuantizacion bfp4 y la activacion de solo 3B parametros por token permiten servir el modelo en un dispositivo de borde o de laboratorio con TDP de 125 W, sin necesidad de un clúster de GPU.
- Pruebas de tool calling y agentes: el comando `tt-model check --tools` valida el flujo de function calling, adecuado para verificar pipelines de agentes antes de desplegarlos en produccion.
- Benchmarking energetico de inferencia: la model card reporta 0,510 J/token y 59,2 W en el perfil p150, lo que permite construir comparativas de eficiencia energetica frente a alternativas en GPU para un mismo modelo.
- Docencia e investigacion en arquitecturas MoE hibridas: al ser un modelo con componentes Mamba2 y MoE, sirve para estudiar el comportamiento de estas arquitecturas en hardware dedicado y con contexto limitado a 4.224 tokens.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de rendimiento de inferencia sobre una Blackhole p300c (TT-QuietBox 2, limite de 125 W TDP, batch 1, decodificacion trazada sin MTP):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/usuario) | Potencia (W) | Energia (J/token) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p150 | 512 | 128 | 1 | 630,0 | 812,7 | 115,20 | 59,2 | 0,510 |

Notas de la model card: tg128 a profundidad 0 (tg512 en regimen estable: 115,93 tok/s; d4096: 113,45 tok/s).

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole P150 (un chip Blackhole); la medicion se realizo sobre una p300c en TT-QuietBox 2 con limite de 125 W TDP.
- Memoria: 32 GB GDDR6 en el dispositivo, que acota la longitud de contexto maxima via `--max-seq`.
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD >= 2.11, `tt-model-manager`, `ttnn==0.83.0`, SFPI 7.96.0 (instalado automaticamente si difiere).
- No cabe en GPU de consumo: el bundle esta compilado para Tensix/Blackhole, no para CUDA. Para GPU convencionales habria que usar el modelo base en BF16 o una cuantizacion GGUF/AWQ del repositorio original de NVIDIA, no este paquete.
- Opciones de despliegue: `tt-model pull` / `tt-model serve` (servidor compatible con OpenAI en el puerto indicado), con `tt-model check` y `tt-model check --tools` para validacion.
- Latencia y throughput: TTFT de 630 ms con ISL 512 y OSL 128, prefill de 812,7 tok/s y decode de 115,20 tok/s por usuario en regimen de un solo usuario (max_num_seqs: 1). Las peticiones HTTP concurrentes se serializan.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base en la informacion proporcionada, por lo que la comparativa se limita a aspectos estructurales y de despliegue.

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3-Nano-30B-A3B (este bundle, Tenstorrent) | 30B / 3B | 4.224 tokens por defecto (ajustable) | nvidia-nemotron-open-model-license | Requiere Blackhole P150 |
| Nemotron-3-Nano-30B-A3B (upstream NVIDIA, BF16) | 30B / 3B | no disponible | nvidia-nemotron-open-model-license | GPU NVIDIA via safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoria (por ejemplo, otros MoE de 30B con 3B activos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Servicio de un solo usuario: `max_num_seqs: 1`; las peticiones HTTP concurrentes se serializan, lo que lo hace inadecuado para cargas de produccion multiusuario.
- Ventana de contexto por defecto de solo 4.224 tokens, muy inferior a la de modelos comparables; ampliable pero limitada por los 32 GB GDDR6 del dispositivo.
- Decodificacion greedy por defecto, sin muestreo configurable documentado.
- Primer arranque lento: empaquetado de caches MoE y compilacion de kernels TT-NN; cada nueva longitud de prompt se compila una vez en cache.
- Sesgos y riesgo de alucinacion: no documentados en la model card; deben evaluarse de forma independiente sobre el modelo base.
- Restricciones de licencia: los pesos se rigen por la NVIDIA Nemotron Open Model License, que puede imponer condiciones al uso comercial; los scripts y el servidor son Apache-2.0. Es necesario revisar la licencia upstream antes de un despliegue comercial.
- Dependencia fuerte del hardware: no es portable a GPU CUDA ni a CPU; requiere Blackhole P150 y TT-KMD >= 2.11.
- Idiomas soportados no declarados en la informacion disponible.

## Enlaces

- Repositorio del bundle: https://huggingface.co/Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model
- Pesos empaquetados para Tenstorrent: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/4643e3a330d8e5e4f9b9e2ecf6ba9015f36c9fa6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/d402c27338b8f267a45f9dcf790f3bef5800e62b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
