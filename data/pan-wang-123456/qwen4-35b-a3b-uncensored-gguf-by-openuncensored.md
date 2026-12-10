# Pan-Wang-123456/Qwen4-35B-A3B-Uncensored-GGUF-by-OpenUncensored

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-by-OpenUncensored es un espejo de respaldo del repositorio OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF, una versión cuantizada en GGUF de un modelo de la familia Qwen con arquitectura de mezcla de expertos (MoE) y capacidades multimodales. El autor de este repositorio concreto, Pan-Wang-123456, declara explícitamente en la model card que se trata de una copia de servicio creada para preservar la disponibilidad de los pesos en caso de que el repositorio original sea retirado o cambie de licencia. No se trata, por tanto, de un desarrollo propio, sino de una réplica de un artefacto de terceros.

El modelo subyacente se presenta como una variante "uncensored" de un hipotético Qwen4 de 35B de parámetros totales con 3B activos por token, aunque el dato real de safetensors del repositorio refleja 55.518.065.792 parámetros totales, una discrepancia que conviene tener en cuenta. El repositorio solo incluye la cuantización Q4_K_M (36,01 GB) junto con un proyector multimodal en BF16 (0,90 GB), lo que confirma el soporte de visión. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es limitada pero ilustrativa: documenta un caso de espejo de preservación, muestra el estado de las cuantizaciones GGUF con imatrix para modelos MoE multimodales y sirve como referencia para evaluar la fiabilidad de los metadatos en repositorios de terceros. La información publicada por el autor es mínima (no hay pipeline declarado, ni idiomas, ni benchmarks), por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, multimodal (incluye proyector mmproj) |
| Parametros totales | 55.518.065.792 (dato real de safetensors); el nombre del modelo indica 35B |
| Parametros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF), BF16 para el proyector multimodal |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) y GGUF BF16 para mmproj |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de lo que sugiere el nombre del modelo: una mezcla de expertos con 35B de parámetros totales y 3B activos por token. El dato real de safetensors (55.518.065.792 parámetros) contradice esa cifra, lo que puede deberse a que el nombre comercial no refleja el recuento exacto o a que la variante "uncensored" haya sido sometida a un proceso de fusión o expansión que altere el total. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

El repositorio incluye un archivo `mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf` de 0,90 GB, lo que confirma que el modelo incorpora un codificador visual y por tanto capacidades de imagen. La cuantización Q4_K_M se ha generado presumiblemente con imatrix (la etiqueta del repositorio lo indica), una técnica que calibra los pesos de cuantización con una matriz de importancia para reducir la pérdida de calidad en modelos grandes y MoE. No hay información sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Procesamiento multimodal de imágenes: el archivo mmproj indica soporte de entrada visual.
- Razonamiento y matemáticas: no confirmado por el autor, pero esperable en un modelo de esta familia.
- Generación de código: no confirmado por el autor.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo "uncensored": el nombre indica que se han reducido o eliminado los filtros de rechazo, lo que afecta al comportamiento en dominios sensibles.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Preservación y archivo de pesos: el propósito declarado del repositorio es servir de respaldo si el original desaparece; se usaría como fuente alternativa de descarga para garantizar la reproducibilidad de experimentos.
- Despliegue local en estaciones de trabajo con GPU de gran memoria: al estar en GGUF Q4_K_M, puede cargarse con llama.cpp u Ollama en equipos con suficiente VRAM o RAM, sin depender de servicios en la nube.
- Investigación sobre alineación y censura: al ser una variante "uncensored", permite estudiar cómo cambia el comportamiento del modelo al eliminar filtros de rechazo, comparándolo con la versión original.
- Procesamiento de documentos con imágenes: el proyector multimodal permite extraer información de capturas, diagramas o formularios escaneados en un pipeline local.
- Evaluación de cuantizaciones: el archivo Q4_K_M con imatrix sirve para medir la degradación de calidad frente a los pesos originales en tareas de razonamiento y generación.
- Pruebas de integración con servidores compatibles con la API de Hugging Face: la etiqueta endpoints_compatible facilita montar un endpoint local para prototipos.
- Análisis de conversaciones multi-turno en entornos controlados: útil para experimentar con diálogos largos, aunque la longitud de contexto no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 36,01 GB, por lo que se necesitan al menos ~37-40 GB de VRAM para cargarlo completo en GPU; con offloading a RAM el requisito de VRAM baja, pero la latencia aumenta.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX 6000 Ada (48 GB) o dos RTX 4090 (24 GB cada una) en configuración multi-GPU.
- ¿Cabe en consumer GPU? Una sola RTX 4090 (24 GB) no es suficiente para el Q4_K_M completo; sí cabría con cuantizaciones más agresivas (Q2/Q3) no incluidas en este repositorio, o mediante offloading parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para el proyector multimodal se requiere un runtime que soporte mmproj (llama.cpp con soporte multimodal).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este espejo) | 55,5B reales / 3B activos (según nombre) | no disponible | Apache 2.0 | GGUF Q4_K_M | Repositorio de terceros, 0 descargas |
| Qwen2.5-VL-32B | 32B | 128K (típico en la familia) | Apache 2.0 | safetensors, GGUF | Repositorio oficial |
| Mixtral 8x7B | 46,7B / 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | Repositorio oficial |
| Llama 3.3 70B | 70B | 128K | Llama 3.3 Community License | safetensors, GGUF | Repositorio oficial |

La comparación es aproximada: no se dispone de datos de rendimiento del modelo de este repositorio, y las cifras de contexto y parámetros de los alternativos corresponden a sus especificaciones publicadas, no a una evaluación directa frente a este espejo.

## Limitaciones y advertencias

- Repositorio espejo sin mantenimiento propio: el autor no garantiza actualizaciones ni correcciones; la fuente de verdad es el repositorio original OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF.
- Discrepancia de parámetros: el nombre indica 35B pero safetensors reporta 55,5B; conviene verificar antes de planificar recursos.
- Naturaleza "uncensored": al haberse reducido los filtros de rechazo, el modelo puede generar contenido sensible, ofensivo o inseguro; no es adecuado para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación: no cuantificado por el autor; en modelos de este tamaño y con cuantización Q4_K_M la degradación puede ser notable en tareas de razonamiento fino.
- Idiomas no declarados: no hay garantía de calidad multilingüe más allá del inglés o el chino, idiomas habituales en la familia Qwen.
- Contexto no documentado: planificar pipelines con ventanas largas sin conocer el límite real es arriesgado.
- Licencia Apache 2.0 declarada, pero la procedencia de los pesos originales y posibles restricciones del modelo base no están verificadas; para uso comercial conviene consultar el repositorio fuente.
- Cero descargas y cero likes: no hay evidencia de uso ni validación comunitaria de esta copia.
- Solo se incluye la cuantización Q4_K_M; no hay alternativas de mayor o menor precisión en este repositorio.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Pan-Wang-123456/Qwen4-35B-A3B-Uncensored-GGUF-by-OpenUncensored
- Repositorio original: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- Commit de origen: 81a0b3d826fcfb27cdc3a04ee91df94218a451d7
