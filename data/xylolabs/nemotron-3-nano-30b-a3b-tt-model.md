# Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model

## Resumen
Nemotron-3-Nano-30B-A3B-tt-model es un paquete de despliegue comunitario, publicado por Xylolabs, que ejecuta el modelo NVIDIA Nemotron-3-Nano-30B-A3B-BF16 sobre aceleradores Tenstorrent Blackhole P150 mediante una pila propia (tensix-runner, tensix-kernels y tt-model-manager sobre ttnn 0.83.0). No es un modelo entrenado de nuevo: es una redistribucion cuantizada a bfp4 en formato empaquetado (bfp4-packed) del modelo base de NVIDIA, con un servidor HTTP compatible con la API de OpenAI.

El modelo subyacente es un transformer hibrido con capas Mamba2 y mezcla de expertos (MoE) de 30B parametros totales y 3B activos (de ahi el sufijo 30B-A3B). Su relevancia practica esta en que permite servir un MoE de 30B en un unico chip Blackhole P150 con unos 0,50 J/token medidos, y en cuatro chips P300 en configuracion TP4 con unos 161 tokens/s de generacion.

La ficha disponible es escasa en datos de entrenamiento y capacidades del modelo base; todo lo relativo a arquitectura interna, dataset o benchmarks no aparece en la informacion proporcionada y se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Mamba2 y mezcla de expertos (MoE); inferencia sobre Tenstorrent Blackhole con ttnn 0.83.0 |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 4.224 tokens por defecto (--max-seq ajustable dentro del limite de 32 GB GDDR6) |
| Tipos de cuantizacion | bfp4 empaquetado (bfp4-packed); modelo base en BF16 |
| Idiomas soportados | no disponible |
| Licencia | pesos: nvidia-nemotron-open-model-license; scripts y servidor del bundle: Apache-2.0 |
| Formato de pesos | bfp4-packed para TT-NN; pesos cargados desde Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix (revision 343728d598ee) |

## Arquitectura y entrenamiento
El modelo base, NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, combina capas de atencion/Mamba2 con capas MoE: de los 30B parametros solo se activan aproximadamente 3B por token, lo que reduce el coste de inferencia respecto a un denso equivalente. La variante de Xylolabs no modifica la arquitectura, sino que repaqueta los expertos a bfp4 (formato de bloque de Tenstorrent) y compila kernels TT-NN especificos para el chip Blackhole.

La model card no detalla tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se describe ningun mecanismo de decodificacion especulativa: la decodificacion es greedy en dispositivo y, segun la nota de rendimiento, se mide con decode trazado simple sin MTP (multi-token prediction). La innovacion tecnica principal del paquete es el soporte de vLLM sobre tt-model-manager con un servidor HTTP compatible con OpenAI.

## Capacidades
- Generacion de texto autoregresiva con contexto largo (hasta el limite configurable de la ventana, 4.224 tokens por defecto).
- Soporte de tool calling o function calling: la guia incluye una comprobacion explicita con `tt-model check --tools`.
- Ejecucion de razonamiento multi-turno en un unico usuario servido (max_num_seqs: 1), con peticiones HTTP concurrentes serializadas.
- Exposicion mediante API HTTP compatible con OpenAI, lo que facilita integrarla en clientes existentes.
- Cuantizacion bfp4 empaquetada orientada a accelerators Tenstorrent Blackhole P150 y P300 (TT-QuietBox 2).
- Capacidades multilingues, de codigo, matematicas o vision: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente conversacional de un solo usuario en una estacion de trabajo con Blackhole P150: el modelo se sirve con tt-model serve en el puerto 20000 y se consulta con un cliente compatible con OpenAI; la ventana de 4.224 tokens cubre conversaciones medianas con contexto acumulado.
- Automatizacion con tool calling en un agente local: la comprobacion `--tools` y la API compatible permiten conectar el modelo a scripts que ejecutan funciones del sistema, con la limitacion de que solo se atiende una peticion a la vez.
- Prototipado de aplicaciones de razonamiento de bajo consumo: con 0,503 J/token y 70,5 W medidos en P150, es adecuado para entornos donde el consumo electrico y la refrigeneracion son restrictivos (oficina, laboratorio, borde).
- Evaluacion de arquitecturas MoE hibridas Mamba2 en hardware no GPU: investigadores que comparan el modelo BF16 con la version bfp4-packed pueden medir calidad percibida sin reescribir codigo de despliegue.
- Laboratorios docentes o de investigacion con equipamiento Tenstorrent: al ser un bundle con scripts de instalacion, permite a estudiantes lanzar el modelo sin调配 versiones de ttnn o compilar kernels manualmente.
- Demostraciones offline de generacion de texto de marca: la naturaleza independiente del proyecto y la licencia del bundle Apache-2.0 facilitan empaquetar demos internas, siempre respetando la licencia de los pesos.

## Benchmarks y rendimiento
La informacion disponible solo incluye mediciones de rendimiento del servidor, no benchmarks de calidad (MMLU, HumanEval, GSM8K u otros).

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Nota |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 598,8 | 855,1 | 130,42 | 70,5 | 0,503 | 1 chip, bfp4-packed (d4096: 127,75) |
| p300x2 | 512 | 128 | 1 | 486,3 | 1.053,0 | 160,79 | 205,8 | 1,150 | 4 chips TP4, bfp4-packed (d4096: 157,06) |

Medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode trazado sin MTP, ttnn 0.83.0, telemetria hwmon a 4 Hz).

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware
- Acelerador: Blackhole P150 (1 chip) o P300/P300C (TT-QuietBox 2, configuracion TP4 con 4 chips).
- Memoria: GDDR6 integrada en Blackhole; la ventana de contexto se ajusta dentro del limite de 32 GB.
- Sistema operativo y software: Linux x86_64, TT-KMD >= 2.11, tt-model (tt-model-manager), ttnn 0.83.0 y SFPI 7.96.0.
- Tiempo de arranque: la primera ejecucion tardo 20 minutos en 4 nucleos de un Ryzen 9 9950X (repack de expertos y compilacion de kernels TT-NN); los arranques posteriores, 54 segundos.
- Despliegue: tt-model pull/serve/check/stop y servidor HTTP compatible con OpenAI; tambien aparece vLLM entre las etiquetas.
- Concurrencia: un solo usuario (max_num_seqs: 1); las peticiones HTTP concurrentes se serializan.
- No cabe en GPU consumer: la pila esta vinculada a hardware Tenstorrent y ttnn 0.83.0; no se proporcionan datos para RTX 4090 u otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Hardware |
|---|---|---|---|---|---|
| Nemotron-3-Nano-30B-A3B-tt-model (Xylolabs) | 30B totales / 3B activos | 4.224 tokens por defecto (ajustable) | 130,4 tok/s en P150; 160,8 tok/s en P300x2 | NVIDIA Nemotron Open Model License (pesos) | Tenstorrent Blackhole P150/P300 |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B / 3B activos | no disponible | no disponible | NVIDIA Nemotron Open Model License | GPU NVIDIA (BF16) |
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix | 30B / 3B activos | no disponible | no disponible | NVIDIA Nemotron Open Model License | Tenstorrent Blackhole |

No hay comparativas de calidad entre el modelo bfp4 y el base BF16 en la informacion disponible.

## Limitaciones y advertencias
- Servicio de un solo usuario: max_num_seqs 1 y serializacion de peticiones concurrentes; no apto para cargas multiusuario.
- Ventana de contexto por defecto de 4.224 tokens; ampliarla depende de los 32 GB GDDR6 del chip y de la memoria de trabajo del servidor.
- Decodificacion greedy por defecto, sin MTP; la calidad de salida no se ha evaluado publicamente.
- Primera ejecucion muy lenta (20 minutos) por repack de expertos y compilacion de kernels; requiere planificar el arranque en entornos de CI o reinicios frecuentes.
- Riesgo de alucinacion y sesgos: no hay informacion especifica del modelo base en esta ficha; al derivar de un modelo NVIDIA, hereda las advertencias del mismo.
- Licencia de pesos restrictiva: NVIDIA Nemotron Open Model License; es necesario revisar sus terminos antes de uso comercial. El bundle de scripts y servidor es Apache-2.0, pero no cubre los pesos.
- Proyecto comunitario independiente, no afiliado ni avalado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Sin garantia de soporte, actualizaciones ni verificacion de calidad: apenas 92 descargas y 0 likes en la fecha de consulta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-30B-A3B-tt-model
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Pesos bfp4-packed (Tenstorrent-Tensix): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/nemotron-3-nano-30b-a3b-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Licencia de pesos: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
