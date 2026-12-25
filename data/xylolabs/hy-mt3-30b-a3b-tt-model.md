# Xylolabs/Hy-MT3-30B-A3B-tt-model

## Resumen
Hy-MT3-30B-A3B-tt-model es un paquete de despliegue cuantizado y adaptado por Xylolabs para ejecutar en hardware Tenstorrent Blackhole P150 (un solo chip) el modelo base tencent/Hy-MT3-30B-A3B, un modelo MoE de 30B parámetros totales y 3B parámetros activos orientado a generación de texto.

El paquete se apoya en el stack de Xylolabs (tensix-runner y tensix-kernels) sobre ttnn 0.83.0 y expone un servidor HTTP compatible con la API de OpenAI, gestionado mediante la herramienta tt-model-manager. La motivación principal es habilitar la inferencia del modelo de Tencent en silicio no NVIDIA con cuantización bfp4, algo que el modelo original no ofrece de fábrica.

Es relevante porque permite evaluar un MoE de 30B sin GPU convencional y porque documenta de forma transparente parámetros operativos (pesos de 24,39 GB en formato bfp4m-packed, `max_num_seqs = 1`, `max_model_len = 4224`). Publicado el 21 de diciembre de 2026 y actualizado el 24 de diciembre de 2026, el repositorio no registra todavía descargas ni likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de tencent/Hy-MT3-30B-A3B, detalles internos no disponibles en esta ficha) |
| Parámetros totales | 30B (según identificador del modelo base) |
| Parámetros activos | 3B (según identificador del modelo base) |
| Longitud de contexto | 4224 tokens en el servidor HTTP (`max_model_len = 4224`) |
| Tipos de cuantización | bfp4 (bfp4m-packed) para los pesos; el stack JSON se empaqueta sobre Tenstorrent Blackhole |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del paquete; pesos según tencent/Hy-MT3-30B-A3B) |
| Formato de pesos | bfp4m-packed (24,39 GB); no disponible formato adicional |
| Hardware objetivo | 1x Tenstorrent Blackhole P150 |
| Runtime | tensix-runner + tensix-kernels sobre `ttnn==0.83.0`; servidor HTTP compatible OpenAI |
| Gestión de despliegue | tt-model-manager (`tt-model pull/serve/check/stop`) |
| Requisitos de sistema | Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (provisto por `install.sh`) |
| Concurrencia | Single-request (`max_num_seqs = 1`) |
| Tamaño del bundle de pesos | 24,39 GB (repo `Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix`, revisión `b78ad8b0b410`) |
| Fecha de publicación | 2026-12-21 |
| Última actualización | 2026-12-24 |

## Arquitectura y entrenamiento
El modelo subyacente, tencent/Hy-MT3-30B-A3B, es un transformer con mezcla de expertos (MoE) de 30B parámetros totales de los que 3B se activan por token. La ficha de la model card de este paquete no detalla capas, número de expertos, algoritmo de enrutamiento, tamaño del dataset ni fases de entrenamiento (pretraining, SFT, RLHF o DPO), por lo que esos datos deben consultarse en la card del modelo base de Tencent.

La contribución específica de Xylolabs es la portabilidad: empaqueta los pesos del modelo en bfp4m-packed (24,39 GB), recompila los kernels de expertos mediante tensix-kernels y los expone a través de tensix-runner sobre ttnn 0.83.0 con un servidor HTTP compatible con OpenAI. No se documenta cuantización de activaciones, decodificación especulativa ni cambios en la arquitectura del modelo base.

## Capacidades
- Generación de texto en modo chat y en formato de finalizaciones, en el formato esperado por la API HTTP compatible con OpenAI.
- Servicio HTTP con endpoint compatible con la API de OpenAI, apto para integrarse con clientes existentes.
- Ejecución de un modelo MoE de 30B parámetros totales con 3B activos sobre silicio Tenstorrent Blackhole P150.
- Cuantización bfp4 de los pesos para reducir huella a 24,39 GB sin GPU discreta.
- Gestión del ciclo de vida mediante tt-model-manager (`pull`, `serve`, `check`, `stop`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking"; si el modelo base las ofrece, deben verificarse en la card de tencent/Hy-MT3-30B-A3B.
- Multilingüismo: no disponible.

## Casos de uso
- Evaluación de Tenstorrent Blackhole P150: desplegar un MoE de 30B real con `tt-model pull --with-weights` y `tt-model serve` para medir capacidad y latencia del chip en un entorno reproducible, aprovechando el stack tensix-runner + ttnn 0.83.0.
- Prototipado de servicios LLM en entornos sin GPU NVIDIA: el servidor HTTP compatible con OpenAI permite conectar clientes existentes (por ejemplo, bibliotecas que hablan la API de OpenAI) sin reescribir la capa de acceso.
- Investigación de cuantización bfp4: analizar la degradación de calidad de un modelo MoE de 30B al pasar a pesos bfp4m-packed de 24,39 GB frente al modelo base en precisión original.
- Integración en pipelines de generación de texto con contexto moderado (hasta 4224 tokens), útil para resúmenes, reescritura y clasificación de documentos cortos donde la ventana de 4K sea suficiente.
- Benchmarking de infraestructura: comparar el rendimiento de Blackhole P150 frente a GPU con `max_num_seqs = 1`, ya que el servidor está limitado a una petición simultánea, lo que acota el experimento a una cola secuencial.
- Entorno de desarrollo local con agentes: la card ofrece un prompt listo para agente que ejecuta `tt-model pull` y sigue el slowstart documentado, apropiado para que un agente de programación aprovisione el servicio en Linux x86_64.
- Reproducibilidad académica de cuantizaciones: al fijar commits en `install.sh` y una revisión concreta del repo de pesos (`b78ad8b0b410`), sirve para experimentos que exigen versiones exactas de kernels y binarios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La card remite a `Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix` para mediciones de rendimiento y precisión, pero esos datos no están incluidos en la información proporcionada.

Datos operativos sí documentados:
- Tiempo de arranque inicial (tras descarga, en 4 núcleos de Ryzen 9 9950X): 16 minutos, debido a reempaquetado de expertos y compilación de kernels TT-NN.
- Tiempo de arranque posterior: 99 segundos.
- Concurrencia máxima: 1 secuencia (`max_num_seqs = 1`).
- Longitud máxima de contexto del servidor: 4224 tokens.

## Requisitos de hardware
- Acelerador obligatorio: 1 chip Tenstorrent Blackhole P150 (silicio Tensix). No hay variante documentada para GPU convencional.
- VRAM: no disponible; el modelo no se distribuye para GPU en esta ficha. El paquete ocupa 24,39 GB de pesos en formato bfp4m-packed.
- GPU recomendadas: no disponibles; el objetivo declarado es Blackhole P150.
- Compatibilidad con GPU de consumo: no aplica a esta publicación (no es un despliegue CUDA).
- Requisitos de sistema: Linux x86_64, TT-KMD >= 2.11, SFPI 7.96.0 (instalado por `install.sh` si falta), ttnn 0.83.0.
- Despliegue: tt-model-manager con comandos `pull --with-weights`, `serve --port 20000`, `check` y `stop`; servidor HTTP compatible con OpenAI.
- Otros runtime citados en tags: vLLM (tag declarado), sin instrucciones específicas de despliegue para ese backend en la card.
- Latencia y throughput: no disponibles; solo se documentan tiempos de arranque (16 min inicial, 99 s en reinicios).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-30B-A3B-tt-model | 30B | 3B | 4224 tokens (servidor) | Tenstorrent Blackhole P150 | Apache-2.0 (paquete y pesos) | Hugging Face, 0 descargas, 0 likes |
| tencent/Hy-MT3-30B-A3B (modelo base) | 30B | 3B | no disponible | GPU estándar (según su card) | Apache-2.0 | Hugging Face (referenciado) |
| Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix | no disponible en esta ficha | no disponible | no disponible | Tenstorrent Blackhole P150 | Apache-2.0 (indicado en la card del paquete) | Hugging Face (revisión `b78ad8b0b410` con pesos) |

No se dispone de otros modelos comparables del mismo tamaño y tarea con datos concretos en la información proporcionada.

## Limitaciones y advertencias
- Concurrencia restringida: `max_num_seqs = 1` implica que el servidor atiende una única petición a la vez, lo que impide despliegues en producción con carga concurrente.
- Contexto limitado: `max_model_len = 4224` tokens, sensiblemente menor que los modelos actuales de 32K o 128K, y muy por debajo de lo habitual en MoE de 30B.
- Arranque inicial costoso: 16 minutos en la primera ejecución por reempaquetado de expertos y compilación de kernels TT-NN, aunque los reinicios bajen a 99 segundos.
- Dependencia dura de hardware: requiere Blackhole P150, TT-KMD >= 2.11 y SFPI 7.96.0; no hay ruta CUDA en esta publicación.
- Riesgo de alucinación: al ser un modelo de lenguaje, existe riesgo de alucinación; no se documentan tasas ni benchmarks de fiabilidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene verificar la card del modelo base antes de usar en un dominio lingüístico concreto.
- Licencia: paquete Apache-2.0 con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; los pesos siguen la licencia de tencent/Hy-MT3-30B-A3B (Apache-2.0). Debe mantenerse el NOTICE correspondiente.
- Aviso legal: proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Estado incipiente: 0 descargas y 0 likes en el momento de la consulta (24 de diciembre de 2026), lo que implica escasa validación comunitaria.
- La card no documenta benchmarks, lo que dificulta evaluar la pérdida de calidad frente al modelo base antes de producción.
- El servidor se expone como compatible con OpenAI, pero no se detallan endpoints, parámetros de muestreo ni límites de peticiones, por lo que conviene validar la compatibilidad real.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-tt-model
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Repositorio de pesos y benchmarks: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Recurso gráfico de la card: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Recurso gráfico (tema oscuro): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup-dark.svg
