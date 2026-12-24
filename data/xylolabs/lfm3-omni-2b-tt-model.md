# Xylolabs/LFM3-Omni-2B-tt-model

## Resumen

LFM3-Omni-2B-tt-model es un paquete de despliegue creado por Xylolabs que permite ejecutar el modelo LiquidAI/LFM3-Omni-2B sobre aceleradores Tenstorrent Blackhole P150 (un chip) mediante los componentes tensix-runner y tensix-kernels sobre ttnn 0.83.0. No es un modelo entrenado desde cero: es un bundle de ejecución que incluye scripts de instalación, un manifiesto y pesos cuantizados en bfp8 de 2,10 GB, servidos a través de un servidor HTTP compatible con OpenAI.

El interés reside en la portabilidad: los modelos de LiquidAI están diseñados para arquitecturas no convencionales y este bundle demuestra su ejecución en hardware Tenstorrent en lugar de GPU convencionales, con un perfil medido de 64,5 ms de TTFT, 7.936,2 tokens/s de prompt processing y 78,89 tokens/s de generación para ISL 512 y OSL 128 con un único usuario. Es un artefacto de nicho orientado a despliegues en Blackhole y al ecosistema tt-model-manager/tt-model-catalog.

La ficha describe el paquete tal como se publica; los datos de arquitectura del modelo base LFM3-Omni-2B no aparecen detallados en la información disponible y se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LiquidAI/LFM3-Omni-2B; el bundle ejecuta sobre ttnn 0.83.0 en Tenstorrent Blackhole) |
| Parametros totales | 2B (segun el nombre del modelo base); recuento exacto no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4.224 tokens (max_model_len del servidor del bundle) |
| Tipos de cuantizacion | bfp8 (block float 8); pesos en bfp8/, 2,10 GB |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 para los pesos; scripts y manifiesto del bundle en Apache-2.0 |
| Formato de pesos | Pesos bfp8 cargados desde Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix (commit 54eba3b24986); formato exacto de fichero no disponible |

## Arquitectura y entrenamiento

El bundle no aporta información sobre la arquitectura interna ni sobre el proceso de entrenamiento de LFM3-Omni-2B. Lo que sí documenta es la pila de ejecución: tensix-runner y tensix-kernels con commits fijados en install.sh, sobre ttnn 0.83.0, con SFPI 7.96.0 provisionado en el entorno virtual del bundle si es necesario. Los kernels TT-NN se compilan por longitud de prompt en la primera ejecución y se almacenan en `.tt-cache`, lo que implica un coste de compilación inicial dependiente de la longitud de entrada.

Los pesos se sirven desde el repositorio Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix en cuantización bfp8. El repositorio de pesos incluye, según la model card, datos de divergencia KL y de precisión en comprobación de respuestas, pero esos valores no se reproducen en la información disponible.

## Capacidades

- Generación de texto mediante servidor HTTP compatible con OpenAI.
- Soporte de tool calling: el quickstart incluye `tt-model check --tools` para verificar el funcionamiento de llamadas a herramientas.
- Gestión del ciclo de vida del servicio mediante tt-model-manager: `pull`, `serve`, `check` y `stop`.
- Ejecución en un único chip Blackhole P150 sobre QuietBox 2.
- Capacidades multimodales, de visión, audio o de razonamiento extendido: no disponibles en la información proporcionada (aunque el nombre del modelo base incluye "Omni", la model card no las documenta).

## Casos de uso

- Servicio de generación de texto local en hardware Tenstorrent: el bundle expone un endpoint compatible con OpenAI en el puerto 20000, lo que permite sustituir un cliente OpenAI por uno propio sin cambiar el código de integración.
- Validación de tool calling en pipelines de agentes: `tt-model check --tools` permite comprobar de forma reproducible que el modelo emite llamadas a funciones correctamente antes de desplegarlo en un flujo con herramientas.
- Laboratorios y entornos de investigación con Blackhole P150: permite evaluar modelos LiquidAI en un acelerador distinto de GPU, con métricas de TTFT, throughput y potencia registradas en el propio repositorio.
- Despliegue en QuietBox 2 para cargas de un solo usuario: con max_num_seqs = 1 y 4.224 tokens de contexto, encaja en escenarios de asistente personal o generación interactiva donde no se requiere concurrencia.
- Integración en el catálogo tt-model: el bundle declara los tags tt-model-catalog y tt-model-cache, por lo que puede incorporarse a flujos de aprovisionamiento repetibles con tt-model pull.
- Benchmarking de cuantización bfp8: los datos de la tabla de rendimiento (pp 7.936,2 tok/s, tg 78,89 tok/s, 47,3 W, 0,574 J/tok) permiten comparar eficiencia energética frente a otras configuraciones del mismo modelo.

## Benchmarks y rendimiento

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 64,5 | 7.936,2 | 78,89 | 47,3 | 0,574 | 1 chip bfp8 (d4096: 77,50) |

Medido en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0). No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K; la model card remite al repositorio de pesos para divergencia KL y precisión de comprobación de respuestas.

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole P150; la medición se realizó en QuietBox 2 con 4x Blackhole p300c (180 W TDP).
- Requisitos de software: Linux x86_64, TT-KMD >= 2.11, tt-model-manager, ttnn 0.83.0 y SFPI 7.96.0 (provisionado por install.sh).
- Huella de pesos: 2,10 GB en bfp8/.
- Consumo medido: 47,3 W en la configuración benchmarkeada, 0,574 J por token.
- No cabe en GPU convencionales: el bundle está orientado a Tenstorrent, no a CUDA.
- Opciones de despliegue: tt-model serve con servidor HTTP compatible con OpenAI; no se documentan vLLM, llama.cpp ni TGI operativos para este bundle (el tag vllm aparece en metadatos, pero el quickstart usa tt-model).
- Limitación de concurrencia: max_num_seqs = 1, por lo que solo atiende una secuencia simultánea.
- Latencia/throughput: TTFT de 64,5 ms, prompt processing de 7.936,2 tok/s y generación de 78,89 tok/s para ISL 512 y OSL 128 con un usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-tt-model (este bundle) | 2B | 4.224 | bfp8 en Blackhole P150 | lfm1.0 (pesos), Apache-2.0 (scripts) | Hugging Face, tt-model |
| LiquidAI/LFM3-Omni-2B | 2B | No disponible | Modelo base; pesos originales | lfm1.0 | Hugging Face |
| Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix | 2B | No disponible | bfp8 (2,10 GB) | Heredada del modelo base | Hugging Face |

No se dispone en la información proporcionada de alternativas comparables de otros autores en hardware Tenstorrent ni de resultados de rendimiento del modelo base en GPU.

## Limitaciones y advertencias

- Servidor de una sola petición: max_num_seqs = 1, lo que impide servir cargas concurrentes.
- Contexto limitado a 4.224 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Primera ejecución lenta: los kernels TT-NN se compilan por longitud de prompt en `.tt-cache`, con coste de arranque proporcional a la variedad de longitudes de entrada.
- Licencia lfm1.0 en los pesos: es una licencia "other", no Apache-2.0; es necesario revisar sus términos antes de uso comercial. Los scripts y el manifiesto sí son Apache-2.0.
- Dependencia de hardware específico: requiere Blackhole P150, TT-KMD >= 2.11 y ttnn 0.83.0; no es portable a GPU sin pasar por el modelo base.
- Proyecto comunitario independiente no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documentan sesgos, riesgos de alucinación ni idiomas soportados en la información disponible; al tratarse de un modelo base de 2B, el riesgo de alucinación debe considerarse como en cualquier modelo de ese tamaño.
- El bundle tiene 0 descargas y 0 "likes" en el momento de la consulta; su madurez y soporte comunitario no están contrastados.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/LFM3-Omni-2B-tt-model
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Pesos: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq (activos gráficos y proyecto relacionado): https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
