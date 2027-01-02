# QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, realizada por QUASAR-QAT para ejecución en Apple Silicon. El modelo base pertenece a la familia Mistral 5 (etiqueta de arquitectura mistral_large5) y combina una arquitectura MoE con visión multimodal (pipeline image-text-to-text) y un cabezal de decodificación especulativa por predicción multi-token (MTP) de profundidad 3. Según el nombre del modelo, cuenta con aproximadamente 95.000 millones de parámetros totales y unos 7.000 millones activos, aunque el repositorio advierte de que el recuento de parámetros no está verificado.

El paquete ocupa 58,47 GB en disco e incluye el codificador de visión Pixtral en BF16 completo y el cabezal MTP, lo que lo convierte en una alternativa de cuantización orientada a máxima fidelidad para Macs con 96 GB o más de memoria unificada. Frente a cuantizaciones equivalentes de la comunidad (oQ4e-mtp), el autor reporta mejoras de fidelidad notables: -62,2 % de divergencia KL en WikiText-2 y -38,8 % en chat multi-turno, manteniendo el mismo tamaño en disco.

Su relevancia radica en que permite ejecutar localmente en hardware Apple un modelo multimodal de escala 95B activando solo ~7B por token, con decodificación especulativa incluida y sin renunciar a la torre de visión, algo poco habitual en cuantizaciones de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal con codificador de vision Pixtral y cabezal MTP (prediccion multi-token) de profundidad 3; etiqueta mistral_large5 |
| Parametros totales | ~95B segun el nombre del modelo (recuento sin verificar) |
| Parametros activos | ~7B segun el nombre del modelo (recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit; la familia QUASAR ofrece tambien MLX-3bit y MLX-2bit y una linea GGUF de 10 niveles |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other", archivo LICENSE.md incluido) |
| Formato de pesos | MLX (safetensors), libreria mlx; tamano del repo 58,5 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de gran escala (~95B parametros totales, ~7B activos por token segun nomenclatura) con codificador de vision Pixtral para entrada image-text-to-text. Sobre el modelo base, la cuantizacion de QUASAR-QAT aplica cuantizacion de 4 bits (denominada QAT, quantized-aware) manteniendo intactos en BF16 tanto el codificador de vision como el cabezal de decodificacion especulativa MTP de profundidad 3, de modo que el proceso de decodificacion especulativa sigue operativo en MLX.

No se dispone de informacion sobre la composicion del dataset de entrenamiento del modelo base, el numero de tokens procesados, ni sobre fases de RLHF o DPO. En cuanto al proceso de cuantizacion, el autor reporta que la calibracion se evalua contra logits de referencia BF16 sobre 40 fragmentos de 2048 tokens en WikiText-2 y en un conjunto de chat multi-turno, obteniendo 98,44 % de acuerdo Top-1 en Wiki y 96,95 % en chat.

## Capacidades

- Generacion de texto conversacional en modo multi-turno.
- Comprension de imagenes: pipeline image-text-to-text con codificador Pixtral en BF16, incluyendo vision de alta fidelidad respecto al modelo original.
- Decodificacion especulativa mediante cabezal MTP de profundidad 3, que acelera la generacion en MLX.
- Arquitectura MoE de ~95B con ~7B activos, que reduce el coste computacional por token.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Rendimiento en codigo, matematicas y benchmarks academicos: no disponible.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo puede atender conversaciones multi-turno con contexto largo gestionado por el KV cache, gracias a la arquitectura MoE que activa solo ~7B parametros por token y al soporte de MTP que reduce la latencia de generacion.
- Analisis de documentos con imagenes en escritorio: al incluir el codificador Pixtral completo, es adecuado para tareas de captura de pantalla, OCR guiado o extraccion de informacion de graficos y tablas en aplicaciones locales sin envio de datos a la nube.
- Prototipado de aplicaciones multimodal con oMLX: el servidor omlx serve permite exponer el modelo como API local compatible con el ecosistema chat, util para desarrollo y pruebas en Apple Silicon.
- Evaluacion de calidad de cuantizacion en investigacion: los datos de KLD y acuerdo Top-1 frente a BF16 permiten usar este repositorio como referencia para estudiar el compromiso fidelidad/tamano en cuantizacion 4-bit.
- Generacion de codigo asistida integrada en editores locales: aunque no hay datos especificos de benchmarks de codigo, el formato MLX y la infraestructura oMLX permiten integrar el modelo en flujos de autocompletado con privacidad total.
- Flujos de trabajo confidenciales en 96 GB+: para entornos donde el modelo debe residir completamente en el equipo sin conexion externa, este es el paquete de mayor fidelidad de la familia QUASAR MLX-4bit.

## Benchmarks y rendimiento

Evaluacion reportada por el autor contra logits de referencia BF16 sobre 40 fragmentos de 2048 tokens en WikiText-2 y chat multi-turno retenido:

| Modelo | Tamano en disco | Vision + MTP | Wiki-2048 KLD | Wiki p99.9 | Wiki Top-1 | Chat-2048 KLD | Chat p99.9 | Chat Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **QUASAR MLX-4bit (este repo)** | **58,47 GB** | BF16 + MTP | **0,00129** (-62,2 %) | **0,051** (-47,4 %) | **98,44 %** | **0,01850** (-38,8 %) | **3,218** (-26,7 %) | **96,95 %** |
| mlx-community/oQ4e-mtp | 58,47 GB | BF16 + MTP | 0,00341 | 0,097 | 97,26 % | 0,03022 | 4,392 | 95,39 % |
| QUASAR MLX-3bit | 49,11 GB | BF16 + MTP | 0,02631 | 0,870 | 93,04 % | 0,11032 | 8,950 | 90,04 % |
| mlx-community/oQ3e-mtp | 50,02 GB | BF16 + MTP | 0,03325 | 1,205 | 92,17 % | 0,12864 | 9,031 | 88,79 % |
| QUASAR MLX-2bit | 37,09 GB | BF16 + MTP | 0,11256 | 2,736 | 86,07 % | 0,28444 | 10,674 | 81,79 % |
| mlx-community/OptiQ-3bit | 44,82 GB | Solo texto | 0,13454 | 3,683 | 83,50 % | 0,28754 | 10,992 | 81,66 % |

Perplejidad Wiki-2048: 6,125, que segun el autor coincide con la referencia BF16. No se han publicado benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 96 GB o mas para este paquete (58,47 GB en disco + KV cache + overhead del sistema).
- 64 GB Mac: el propio autor recomienda MLX-3bit (49,11 GB) para contexto largo o MLX-4bit en contexto ajustado subiendo el limite de memoria wired de macOS.
- 48 GB Mac: se recomienda MLX-2bit (37,09 GB), que incluye Vision y MTP.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el formato MLX esta orientado a Apple Silicon y no es directamente compatible con esas GPUs (se sugiere la version GGUF del mismo autor para llama.cpp/Ollama/LM Studio).
- Opciones de despliegue: oMLX v0.8.6 o superior (unica plataforma documentada, con soporte de Mistral 5, vision y MTP); la familia GGUF de QUASAR-QAT soporta llama.cpp, LM Studio y Ollama.
- Rendimiento/latencia: no disponible; el cabezal MTP de profundidad 3 esta destinado a decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Tamano disco | Vision + MTP | Wiki Top-1 | Chat Top-1 | Disponibilidad |
|---|---:|---:|---:|---:|---|
| QUASAR MLX-4bit (este repo) | 58,47 GB | Si / Si | 98,44 % | 96,95 % | Apple Silicon, oMLX |
| mlx-community/oQ4e-mtp | 58,47 GB | Si / Si | 97,26 % | 95,39 % | Apple Silicon |
| QUASAR MLX-3bit | 49,11 GB | Si / Si | 93,04 % | 90,04 % | Apple Silicon, 64 GB Macs |
| QUASAR MLX-2bit | 37,09 GB | Si / Si | 86,07 % | 81,79 % | Apple Silicon, 48 GB Macs |
| mlx-community/OptiQ-3bit | 44,82 GB | No / No | 83,50 % | 81,66 % | Apple Silicon (solo texto) |

Todos los modelos comparados derivan del mismo modelo base (mistralai/NemoChonk-Nano-95B-A7B-Preview); no se dispone de comparativas contra modelos de otros proveedores con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Recuento de parametros no verificado: los ~95B totales y ~7B activos provienen del nombre del modelo y el repositorio advierte de que no deben usarse para inferir tamano de pesos o VRAM.
- La licencia "Mistral 5 Ecosystem Open-Weight License" es de tipo "other" y puede imponer condiciones de atribucion o restricciones de uso comercial; es necesario revisar LICENSE.md antes de desplegar en produccion.
- Solo disponible para Apple Silicon con MLX y requiere oMLX v0.8.6+; no es ejecutable en GPUs NVIDIA ni con vLLM/TGI directamente.
- La mayoria de Macs de 64 GB no pueden cargar este paquete con contexto largo; el autor indica que solo cabe subiendo el limite de memoria wired de macOS.
- Riesgo de alucinacion generico de modelos de lenguaje: no se han publicado evaluaciones de veracidad ni de sesgos en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza soporte multilingue de calidad.
- No hay datos sobre tool calling, capacidades de agentes o rendimiento en codigo y matematicas.
- Repositorio recien creado (0 descargas, 0 likes) con evaluacion de fidelidad realizada unicamente por el propio cuantizador, sin verificacion independiente.
- Los parametros de muestreo recomendados por el autor son temperature=1.0, top_p=1.0 y min_p=0.005.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante MLX-3bit: https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Variante MLX-2bit: https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Linea GGUF: https://huggingface.co/QUASAR-QAT/NemoChonk-Nano-95B-A7B-Preview-GGUF
- oMLX: https://github.com/jundot/omlx
