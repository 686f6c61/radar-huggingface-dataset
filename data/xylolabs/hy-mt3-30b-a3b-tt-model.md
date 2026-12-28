# Xylolabs/Hy-MT3-30B-A3B-tt-model

## Resumen

Hy-MT3-30B-A3B-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo `tencent/Hy-MT3-30B-A3B` (un modelo de 30.000 millones de parámetros con arquitectura A3B, es decir, con aproximadamente 3.000 millones de parámetros activos por token, lo que indica un diseño de mezcla de expertos) sobre una única chip Tenstorrent Blackhole P150. No redistribuye pesos nuevos: es un bundle de scripts, manifiesto y kernels (`tensix-runner`, `tensix-kernels`, `tt-model-manager`) que carga pesos cuantizados en formato `bfp4m-packed` desde el repositorio `Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix` (24,39 GB).

El interés es doble. Por un lado, demuestra la portabilidad de un modelo MoE de gran tamaño a hardware no NVIDIA mediante un servidor HTTP compatible con OpenAI, con ventana de contexto limitada a 4.224 tokens y `max_num_seqs = 1`. Por otro, sirve como referencia documental de cuantización binaria de coma flotante (BFP4) y compilación de kernels TT-NN para aceleradores Tensix, con tiempos de arranque medidos (99 segundos en 4 núcleos de un Ryzen 9 9950X tras la primera compilación).

El modelo base procede de Tencent y su licencia Apache-2.0 se mantiene en los pesos; el bundle de scripts añade también Apache-2.0 con copyright de Jiyong Youn y Xylolabs. La ficha se actualiza al día siguiente de su creación con mejoras en el manejo de tool calling y errores de petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el sufijo A3B y la presencia de «expertos» en el changelog indican mezcla de expertos (MoE) con unos 3.000 millones de parámetros activos |
| Parametros totales | 30B (por nombre del modelo) |
| Parametros activos | ~3B (por nombre del modelo, arquitectura A3B) |
| Longitud de contexto | 4.224 tokens (`max_model_len = 4224` en el servidor) |
| Tipos de cuantizacion | BFP4 (`bfp4m-packed`), packing específico para Blackhole |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto); pesos siguen la licencia de `tencent/Hy-MT3-30B-A3B`, también Apache-2.0 |
| Formato de pesos | `bfp4m-packed/` (24,39 GB), no safetensors estándar ni GGUF |

## Arquitectura y entrenamiento

De la información disponible no se detalla la arquitectura interna del modelo base. Los indicios del nombre (`Hy-MT3-30B-A3B`, tags `hy_v3`) y del changelog («repacks the experts») apuntan a un transformer con mezcla de expertos dispersa (MoE): 30.000 millones de parámetros totales y unos 3.000 millones activos por token. No se publican en esta ficha datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF, DPO u otras técnicas de alineamiento.

La innovación relevante de este bundle es el backend de ejecución: cuantización BFP4 empaquetada para la ISA Tensix de Blackhole, kernels propios compilados con TT-NN (`ttnn==0.83.0`) y un servidor HTTP compatible con la API de OpenAI, todo orquestado por `tt-model-manager`. En el primer arranque se reempaquetan los expertos y se compilan los kernels; los lanzamientos posteriores evitan ese coste (99 segundos en 4 núcleos de un Ryzen 9 9950X).

## Capacidades

- Generación de texto en modo chat (pipeline `text-generation`); el benchmark habitual de este tipo de bundles demuestra el protocolo de chat, pero no se detallan dominios específicos.
- Tool calling / function calling: el changelog del 2026-12-27 indica que los resultados de herramientas se presentan en el formato del modelo, las llamadas a herramientas se reconocen y las etiquetas de herramientas se conservan en las respuestas.
- Servidor HTTP compatible con OpenAI para integrarse en clientes y frameworks existentes.
- Capacidad multilingüe: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Visión, audio u otras modalidades: no disponible (el pipeline declarado es solo texto).
- Ejecución en una única Blackhole P150 con 24,39 GB de pesos, lo que permite despliegues de borde sin GPU NVIDIA.

## Casos de uso

- Servir un modelo de 30B en hardware Tenstorrent: el bundle elimina la complejidad de compilar kernels y reempaquetar expertos, dejando un flujo de tres comandos (`pull`, `serve`, `check`) para levantar un endpoint compatible con OpenAI en una Blackhole P150.
- Prototipado de aplicaciones con tool calling sobre hardware alternativo: el servidor reconoce llamadas a herramientas y devuelve los resultados en el formato esperado por el modelo, útil para agentes sencillos en entornos sin GPU.
- Evaluación comparativa de cuantización BFP4: al cargar pesos `bfp4m-packed` y exponer métricas de precisión en el repositorio de destino (`Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix`), sirve para medir la pérdida de calidad frente al modelo original en fp16/bf16.
- Pruebas de integración en CI de inferencia: un servidor de una sola petición simultánea y contexto fijo de 4.224 tokens es suficiente para suites de humo de prompts y validación de formato de herramientas.
- Reproducción de experimentos en laboratorios con aceleradores Tenstorrent: el pin de versiones (`ttnn==0.83.0`, SFPI `7.96.0`, commits fijados en `install.sh`) permite versionado reproducible de entornos.
- Desarrollo de kernels TT-NN: `tensix-runner` y `tensix-kernels` expuestos en este bundle sirven como base para adaptar el modelo a otras configuraciones (p. ej. `quietbox2`), aunque el soporte documentado en esta card es P150 único.
- Formación de desarrolladores en despliegue alternativo: la guía «Slowstart for humans» y el prompt para agentes de código reducen la barrera para experimentar con inferencia potente fuera del ecosistema NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La card remite a `Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix` para informes de precisión y mediciones de rendimiento.

## Requisitos de hardware

- VRAM equivalente: 24,39 GB de pesos en BFP4 para el modelo de 30B, más overhead de memoria de la pila TT-NN.
- Acelerador: una Tenstorrent Blackhole P150 (un chip); requiere Linux x86_64 y TT-KMD >= 2.11.
- Cuantización soportada: `bfp4m-packed`; no hay variantes GGUF ni safetensors listadas para este bundle.
- Despliegue: `tt-model pull` / `serve` (proyecto `tt-model-manager`), con `tensix-runner` y `tensix-kernels`; no se documenta vLLM, llama.cpp ni Ollama. La etiqueta `vllm` aparece en los tags, pero no se detalla su uso en la card.
- Concurrencia: `max_num_seqs = 1`; no es un servidor para alto throughput.
- Latencia/arranque: primera ejecución con reempaquetado y compilación de kernels; renovaciones posteriores en 99 segundos (4 núcleos de Ryzen 9 9950X). No se aportan tokens/s.
- Consumo y GPU: no cabe en GPU consumer; no se ofrecen equivalentes CUDA.
- Provisión: SFPI 7.96.0 instalado automáticamente en el venv del bundle.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activo) | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-30B-A3B-tt-model | 30B/~3B (MoE) | 4.224 | Blackhole P150 (1 chip) | Apache-2.0 | Tensofrent-compatible bundle en HF (0 descargas al publicar la ficha) |
| tencent/Hy-MT3-30B-A3B | 30B/~3B (MoE) | No disponible | GPU (formato estándar) | Apache-2.0 | Repositorio oficial en HF |
| Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix | 30B/~3B | No disponible | Blackhole | Apache-2.0 (presumible) | Repositorio de pesos `bfp4m-packed` |

No hay disponibles modelos homólogos de terceros para comparar con precisión; la comparativa se limita a las variantes oficiales del mismo modelo base.

## Limitaciones y advertencias

- Restricción de contexto: la ventana se limita a 4.224 tokens en el servidor entregado, menor de lo habitual para un modelo de 30B, y afecta a tareas con documentos largos.
- Concurrencia única (`max_num_seqs = 1`): no apto para producción con múltiples usuarios simultáneos; latencia por petición encolada.
- Idiomas soportados no informados; no se puede asumir español.
- Precisión: la cuantización BFP4 introduce pérdida de exactitud respecto al modelo original; no hay datos de benchmarks que cuantifiquen la degradación.
- Riesgo de alucinación: inherente a un modelo generativo sin datos de evaluación pública en este bundle.
- Sesgos: no disponibles; no se han publicado análisis de sesgo.
- Licencia: los scripts y manifiesto son Apache-2.0; los pesos heredan los términos de `tencent/Hy-MT3-30B-A3B` (Apache-2.0), por lo que el uso comercial es legalmente viable en ambos niveles, aunque conviene revisar avisos de terceros en las dependencias (TT-KMD, SFPI, `ttnn`).
- Requiere Linux x86_64, driver TT-KMD >= 2.11 y una placa Blackhole P150; no es portable a GPU sin reescritura.
- Marcas: proyecto comunitario, sin afiliación con Tenstorrent; los nombres Blackhole, Tensix y Wormhole son marcas de Tenstorrent.
- Estado experimental: 0 descargas y 0 likes al cierre, sin datos de producción; el bundle se actualizó el 2026-12-27 con cambios en formato de herramientas y tolerancia a errores.
- La primera compilación de kernels puede tardar y requiere espacio de disco para SFPI 7.96.0 y el paquete de pesos.

## Enlaces

- Ficha del modelo: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-tt-model
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Pesos cuantizados y benchmarks: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix
- Guía de ejecución: https://modelzoo.xylolabs.com/m/hy-mt3-30b-a3b-tt-model/
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
