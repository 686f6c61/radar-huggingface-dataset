# Serveurperso/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es una conversión temprana a formato GGUF del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario Serveurperso. Se trata de un modelo de tipo mixture-of-experts (MoE) con 95B parámetros totales y 7B activos por token, según indica el propio nombre del checkpoint, y con capacidad de entrada imagen-texto (pipeline image-text-to-text). El repositorio contiene únicamente pesos cuantizados para su uso con llama.cpp.

El autor advierte explícitamente de que esta conversión fue una prueba temprana y recomienda utilizar los ficheros publicados por ggml-org. El repositorio se mantiene como banco de pruebas para un experimento futuro de refinado de los expertos MXFP4 a cuantizaciones de baja precisión mediante un bucle agéntico con la herramienta gguf-refine. La licencia declarada es mistral-5-ecosystem-open-weight-license.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según el nombre del checkpoint; detalles internos no disponibles |
| Parámetros totales | 95B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | 7B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (variantes concretas no disponibles; se mencionan expertos MXFP4 en el modelo base) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos con 95B parámetros totales y 7B activos, lo que permite un coste de inferencia por token propio de un modelo de 7B manteniendo la capacidad de representación de uno de 95B. La model card del repositorio GGUF no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas más allá de la mención a expertos en formato MXFP4 en el modelo base.

Esta conversión se realizó con llama.cpp y se describe como una prueba temprana. El autor mantiene el repositorio para experimentar con el refinado de los expertos MXFP4 a cuantizaciones de baja precisión usando gguf-refine, una herramienta de bucle agéntico.

## Capacidades

- Generación de texto y razonamiento, inferido del pipeline declarado y del tamaño del modelo; no hay documentación específica en la model card.
- Capacidad multimodal de entrada imagen-texto, según el pipeline image-text-to-text declarado en la ficha de Hugging Face.
- Soporte de tool calling y function calling: no disponible en la documentación proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación proporcionada.
- Capacidades multilingües: no disponible; no se listan idiomas.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Inferencia local con llama.cpp: el formato GGUF permite ejecutar el modelo en estaciones de trabajo con GPU de consumo o en CPU, aunque el tamaño del repositorio (66,5 GB) exige almacenamiento y memoria considerables.
- Evaluación comparativa de cuantizaciones: útil para medir el impacto de distintas cuantizaciones GGUF sobre un MoE de 95B con 7B activos antes de adoptar los ficheros oficiales de ggml-org.
- Experimentación con refinado de expertos: el autor mantiene el repositorio para probar gguf-refine sobre los expertos MXFP4, un caso de uso orientado a investigación en compresión de modelos MoE.
- Procesamiento de entradas imagen-texto en local: el pipeline declarado permite alimentar el modelo con imágenes y texto, adecuado para prototipos de descripción o análisis de imágenes sin depender de APIs externas.
- Servicio de inferencia autoalojado: mediante llama.cpp server se puede exponer el modelo como endpoint HTTP para aplicaciones internas, aprovechando el bajo coste por token de un MoE con 7B activos.
- Banco de pruebas para pipelines de cuantización: sirve como referencia para validar herramientas de conversión a GGUF y detectar regresiones de calidad en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación proporcionada. El tamaño del repositorio es de 66,5 GB, lo que da una cota inferior orientativa del espacio en disco necesario, pero no se especifican requisitos de VRAM por cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende de la cuantización concreta, que no se detalla.
- Opciones de despliegue: llama.cpp (formato GGUF), con soporte de servidor HTTP de llama.cpp; otras opciones como vLLM, Ollama o TGI no están documentadas para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo comparte categoría (MoE de gran tamaño con pocos parámetros activos) con otros modelos de mezcla de expertos de la familia Mistral, pero no se dispone de cifras comparables de parámetros, contexto, rendimiento ni licencia de esos modelos en la información disponible.

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B (no verificado) | 7B (no verificado) | No disponible | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Conversión temprana: el propio autor advierte de que fue una prueba inicial y recomienda usar los ficheros de ggml-org en lugar de este repositorio.
- Recuento de parámetros sin verificar: el tamaño de 95B totales y 7B activos proviene del nombre del modelo; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Idiomas no documentados: no se especifica qué idiomas soporta el modelo.
- Contexto no documentado: se desconoce la longitud máxima de contexto.
- Licencia: mistral-5-ecosystem-open-weight-license; deben revisarse sus restricciones antes de cualquier uso comercial.
- Riesgo de alucinación y sesgos: no hay documentación específica en la model card; al ser una conversión de prueba, no se garantiza paridad de calidad con el modelo base.
- Uso en producción: no recomendado con estos ficheros; el autor redirige a la conversión oficial de ggml-org.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Serveurperso/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Conversión recomendada por el autor: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Herramienta gguf-refine: https://github.com/AesSedai/gguf-refine
