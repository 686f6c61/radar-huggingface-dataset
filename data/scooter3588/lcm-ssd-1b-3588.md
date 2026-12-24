# scooter3588/lcm-ssd-1b-3588

## Resumen

`lc-ssd-1b-3588` es una conversión del modelo de difusión latente `latent-consistency/lcm-ssd-1b` (Latent Consistency Model sobre el backbone SSD-1B) al formato RKNN para ejecutarse en la NPU integrada del SoC Rockchip RK3588. Lo publica el usuario `scooter3588` en Hugging Face y va acompañado de scripts de conversión propios alojados en GitHub.

El objetivo es llevar generación de imágenes por difusión a dispositivos embebidos con RK3588 (placas SBC, mini-PC, cajas multimedia) que no tienen GPU NVIDIA, aprovechando la NPU de 6 TOPS del chip. El autor indica que, pese a las limitaciones del formato, las imágenes generadas son "bastante buenas en la mayoría de los casos" y que lo usa como modelo por defecto con su propia herramienta CLI/TUI denominada `scooter`.

Es relevante porque el ecosistema de difusión en NPU domésticas es muy escaso y este repo aporta una receta reproducible (scripts + pesos RKNN) para correr LCM en RK3588. No hay información sobre arquitectura específica más allá del modelo base, ni sobre calidad medida con benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión latente con destilación Latent Consistency (LCM) sobre backbone SSD-1B, convertida a RKNN para NPU Rockchip RK3588. No disponible más detalle en la información proporcionada |
| Parametros totales | No disponible (el nombre indica escala "1B" heredada de SSD-1B; cifra exacta no publicada en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de generación de imágenes, no de texto) |
| Tipos de cuantizacion | Pesos convertidos a formato RKNN para NPU; no se detalla el esquema de cuantización (INT8/INT16/FP16) en la información proporcionada |
| Idiomas soportados | No disponible (modelo texto-a-imagen, prompts presumiblemente en inglés pero no confirmado) |
| Licencia | openrail++ |
| Formato de pesos | RKNN (tamaño del repo: 4.7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `latent-consistency/lcm-ssd-1b`, un modelo de difusión latente de la familia Stable Diffusion destilado con la técnica Latent Consistency Model (LCM), que reduce el número de pasos de muestreo necesarios para generar una imagen (típicamente entre 4 y 8 pasos en lugar de 20-50). El backbone SSD-1B es una variante afinada del U-Net de SD, pero la información proporcionada no detalla la composición exacta de bloques ni los datos de entrenamiento originales.

Sobre esa base, `scooter3588` realiza una conversión de los pesos al formato RKNN para la NPU del RK3588. En la model card se indica expresamente que el modelo se convirtió para usar **un solo núcleo NPU a la vez**, porque la conversión multi-núcleo producía artefactos en las imágenes. Los scripts de conversión están publicados en el repositorio GitHub del autor, lo que permite reproducir o adaptar el proceso a otros backbones o cuantizaciones. No se reportan datos de entrenamiento, fine-tuning adicional, RLHF/DPO ni innovaciones técnicas propias más allá de la compatibilidad con RKNN.

## Capacidades

- Generación texto-a-imagen (text-to-image) a partir de prompts en lenguaje natural, usando el muestreo destilado de Latent Consistency para inferencia en pocos pasos.
- Inferencia sobre la NPU del Rockchip RK3588 en modo de núcleo único, adecuada para dispositivos sin GPU dedicada.
- Integración con la herramienta CLI/TUI `scooter` del autor (probada), y presumiblemente con otras herramientas que acepten RKNN, aunque el autor no lo ha verificado.
- No dispone de capacidades de texto, código ni razonamiento en el sentido de un LLM; es exclusivamente un generador de imágenes.
- No hay información sobre soporte de ControlNet, inpainting, img2img u otros modos avanzados.

## Casos de uso

- Generación de imágenes embebida en placas RK3588: correr el modelo sobre una SBC con RK3588 (por ejemplo, Orange Pi 5 o Radxa Rock 5) para generar ilustraciones o avatares sin GPU, aprovechando la NPU de 6 TOPS del chip.
- Kioscos y cartelería digital: generar dinámicamente imágenes promocionales o fondos personalizados en un dispositivo de bajo consumo, con inferencia en pocos pasos LCM y sin conexión a internet.
- Prototipado de interfaces para juegos o aplicaciones: obtener conceptos visuales rápidos (bocetos de personajes, escenarios) durante desarrollo sin depender de servicios en la nube.
- Integración en pipelines de automatización de contenidos: usar la herramienta `scooter` para generar lotes de cabeceras de blog, miniaturas o ilustraciones en un servidor ARM con RK3588.
- Educación y demostración de difusión en NPU: como ejemplo reproducible (scripts incluidos) de conversión LCM→RKNN y despliegue en un chip ARM embebido, útil en cursos y talleres.
- Aplicaciones offline para privacidad: generar contenido visual sin salida de datos a internet, en entornos donde se requiere confidencialidad.
- Investigación sobre cuantización NPU: la limitación documentada (artefactos al usar varios núcleos NPU) es un caso de estudio interesante sobre cómo afecta el particionado de pesos a la calidad de la difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor se limita a señalar cualitativamente que las imágenes generadas son "bastante buenas en la mayoría de los casos", sin métricas objetivas (FID, CLIP score) ni mediciones de latencia o throughput.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 (o variantes con NPU compatible), con NPU de 6 TOPS.
- No está pensado para GPU CUDA; el repo RKNN se ejecuta en la NPU del RK3588 con algún runtime específico (la herramienta `scooter` del autor).
- VRAM en GPU: no disponible en la información proporcionada.
- No cabe (ni aplica) en GPU consumer NVIDIA como RTX 4090; la plataforma es ARM + NPU.
- Tamaño del modelo en disco: 4.7 GB (tamaño total del repo).
- Opciones de despliegue: herramienta `scooter` (probada por el autor); otras tools/pipelines no han sido verificadas.
- El autor restringe la conversión a un único núcleo NPU para evitar artefactos, lo que limita el paralelismo y previsiblemente el throughput: no se publican cifras de latencia.
- Alternativa de referencia: el modelo base `latent-consistency/lcm-ssd-1b` puede ejecutarse con `diffusers` en GPU, para el que sí existen benchmarks públicos (fuera del alcance de esta ficha).

## Comparativa con modelos similares

| Modelo | Plataforma | Parámetros | Licencia | Comentarios |
|---|---|---|---|---|
| `scooter3588/lcm-ssd-1b-3588` (este repo) | NPU RK3588 (RKNN) | No disponible (escala 1B por nombre) | openrail++ | Sólo un núcleo NPU por artefactos; probado con `scooter` |
| `latent-consistency/lcm-ssd-1b` (modelo base) | GPU (PyTorch/diffusers) | No disponible en la información proporcionada | openrail++ | Referencia original; dispone de benchmarks públicos fuera de este documento |
| `latent-consistency/lcm-dreamshaper-7` | GPU (PyTorch/diffusers) | ~1B-7B según variante | openrail++ (heredada del base) | Alternativa más grande, no apta para RK3588 por tamaño |
| `stable-diffusion.cpp` / repos GGUF de SD | CPU/NPU genéricos | Depende de la variante | Depende del modelo subyacente | Ecosistema distinto (CPU/GGUF) en lugar de RKNN |

La comparativa de rendimiento cuantitativo no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia `openrail++`: permite uso comercial con restricciones (prohibición de reventa de los pesos, atribución y cláusulas sobre usos ilícitos o discriminatorios). Es responsabilidad del usuario revisar los términos completos antes de desplegar en producción.
- El autor indica explícitamente que la conversión multi-núcleo NPU produce artefactos; usar un solo núcleo limita el rendimiento y la escalabilidad.
- Probado únicamente con la herramienta `scooter` del autor; no se valida compatibilidad con otras herramientas o pipelines (por ejemplo, `rknn-toolkit2` estándar u otros runtimes RKNN).
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación por la comunidad, riesgo de errores no detectados.
- No se publican métricas de calidad ni latencias: el rendimiento real en NPU no está caracterizado.
- Como todo modelo de difusión de la familia SD, puede reproducir sesgos presentes en los datos de entrenamiento del backbone SSD-1B, y puede generar contenido no deseado o inapropiado según el prompt.
- No se especifican los idiomas de prompt soportados; la familia SSD-1B está entrenada principalmente con prompts en inglés.
- Riesgo de alucinación visual (contenido incoherente o artefactos) incluso aunque no haya benchmark objetivo: el autor admite artefactos en ciertas configuraciones.
- El tamaño de 4.7 GB corresponde al repo completo; verificar la cuantización efectiva de los pesos RKNN antes de asumir consumo de memoria en NPU.

## Enlaces

- Hugging Face: https://huggingface.co/scooter3588/lcm-ssd-1b-3588
- Modelo base: https://huggingface.co/latent-consistency/lcm-ssd-1b
- Scripts de conversión (repositorio del autor): https://github.com/cloudkucooland/scooter
- No se recogen otros enlaces (paper, blog, demo) en la información proporcionada.
