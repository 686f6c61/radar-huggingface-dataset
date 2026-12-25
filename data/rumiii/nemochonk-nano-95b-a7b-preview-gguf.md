# Rumiii/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la conversión no oficial a formato GGUF, realizada por el usuario Rumiii, del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview desarrollado por Mistral AI. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) de tipo `nemochonk`, con 95.000 millones de parámetros totales y 7.000 millones activos por token, lo que permite ejecutar un modelo de gran escala con un coste de cómputo por inferencia equivalente al de un modelo de 7B.

El modelo acepta texto e imágenes como entrada y genera texto, con una ventana de contexto de hasta 1 millón de tokens y soporte de unos 50 idiomas. Destaca por incorporar niveles de esfuerzo de razonamiento (`low`, `high`, `max`) y decodificación especulativa MTP (Multi-Token Prediction) mediante un modelo borrador opcional.

Esta conversión es relevante porque permite ejecutar el modelo en llama.cpp con cuantizaciones que van de 37,8 GB (Q2_K) a 59,9 GB (BF16), incluyendo una cuantización MXFP4_MOE que conserva los expertos originales en MXFP4, haciendo viable el despliegue local en estaciones de trabajo con suficiente RAM y VRAM combinadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (`nemochonk`), transformer multimodal |
| Parámetros totales | 95B (98.492.739.727 según metadatos del Hub) |
| Parámetros activos | 7B |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantización | MXFP4_MOE (55,2 GB), Q3_K_M (49,2 GB), Q2_K (37,8 GB), BF16 (59,9 GB); proyector multimodal F16/BF16/Q8_0; modelo borrador MTP en MXFP4_MOE (3,53 GB) y BF16 (5,11 GB) |
| Idiomas soportados | Aproximadamente 50 (multilingüe) |
| Licencia | mistral-5-ecosystem-open-weight-license (términos de `other`) |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Entrada | Texto e imágenes |
| Salida | Texto |
| Esfuerzo de razonamiento | `low`, `high`, `max` |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Mistral AI con 95B parámetros totales y 7B activos, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron fases de RLHF o DPO, por lo que esos datos deben consultarse en la ficha del modelo original `mistralai/NemoChonk-Nano-95B-A7B-Preview`.

La innovación más destacable en esta conversión es el soporte de decodificación especulativa mediante MTP: se proporciona un modelo borrador separado (`mtp-*-MXFP4_MOE.gguf` o `mtp-*-BF16.gguf`) que se carga con el parámetro `-md` y `--spec-type draft-mtp`, acelerando la generación a costa de memoria adicional. La cuantización MXFP4_MOE conserva los expertos originales en MXFP4 y cuantiza el resto a Q8_0, mientras que las variantes Q3_K_M y Q2_K se generaron con la matriz de importancia de Unsloth. La conversión se realizó con el commit `c755a7284fb3ac631a8b8c551a269f5bfc195435` de llama.cpp a partir de la revisión `001e8a39c5a0559a4da5683056bcc5547f0a2a18` del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con prompts de sistema y plantillas Jinja (`--jinja`).
- Razonamiento ajustable mediante el parámetro `reasoning_effort` con tres niveles: `low`, `high` y `max`.
- Comprensión de imágenes (pipeline image-text-to-text) mediante archivos `mmproj` y API compatible con OpenAI con entrada `image_url` en base64.
- Capacidad multilingüe en aproximadamente 50 idiomas.
- Decodificación especulativa con modelo borrador MTP para acelerar la generación.
- Servidor local con API compatible con OpenAI (`llama-server`, puerto 8080).
- Soporte de etiquetas think para separar el razonamiento de la respuesta final.

## Casos de uso

- Asistente conversacional de contexto largo: con hasta 1M tokens de ventana, el modelo puede mantener conversaciones o procesar documentos extensos (contratos, informes, bases de código) sin trocear la entrada, reduciendo la pérdida de contexto entre fragmentos.
- Análisis de documentos con imágenes: la combinación de entrada de texto e imagen permite extraer información de capturas, diagramas o páginas escaneadas en un flujo único, usando el proyector `mmproj` con llama-server.
- Razonamiento de alto esfuerzo bajo demanda: tareas de matemáticas, depuración o planificación pueden configurarse con `reasoning_effort` en `high` o `max`, mientras que consultas simples usan `low` para ahorrar tokens.
- Despliegue local en estaciones de trabajo: la cuantización Q3_K_M (49,2 GB) o Q2_K (37,8 GB) permite ejecutar el modelo en equipos con 64-96 GB de RAM combinada y GPU con VRAM suficiente, sin depender de servicios en la nube.
- Generación acelerada con MTP: en entornos interactivos, cargar el modelo borrador `mtp-*-MXFP4_MOE.gguf` con `--spec-type draft-mtp` mejora la velocidad de respuesta en tareas de chat.
- Integración en pipelines compatibles con OpenAI: `llama-server` expone una API compatible con OpenAI, lo que permite sustituir llamadas a APIs comerciales en prototipos de aplicaciones existentes sin cambiar el código cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que las cuatro cuantizaciones pasaron una comprobación aritmética breve en CPU y que los proyectores de imagen y los modelos borrador MTP se probaron con MXFP4_MOE; se trata de pruebas de carga y funcionamiento, no de calidad.

## Requisitos de hardware

- VRAM/RAM combinada: el archivo del modelo más espacio para el contexto y los archivos extra. MXFP4_MOE: 55,2 GB; Q3_K_M: 49,2 GB; Q2_K: 37,8 GB; BF16: 59,9 GB. Añadir el `mmproj` (F16/BF16/Q8_0) para entrada de imagen y, opcionalmente, el modelo borrador MTP (3,53-5,11 GB).
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Con 55,2 GB de pesos en MXFP4_MOE, se requiere un entorno con al menos ~64 GB de VRAM o reparto entre GPU y RAM; configuraciones como A100/H100 de 80 GB o varias GPU de 48 GB podrían alojar el modelo, aunque no hay datos confirmados en la ficha.
- GPU de consumo: Q2_K (37,8 GB) no cabe en una RTX 4090 de 24 GB; requeriría reparto con RAM del sistema o múltiples GPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con el commit `c755a7284fb3ac631a8b8c551a269f5bfc195435` o posterior; descarga directa con `-hf`; API compatible con OpenAI en el puerto 8080. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La model card indica que las ganancias de velocidad con MTP dependen del hardware y de los prompts.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Rumiii/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B totales, 7B activos | Hasta 1M | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face, 6.755 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | Hasta 1M | mistral-5-ecosystem-open-weight-license | Modelo base en Hugging Face |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B totales, 7B activos | No disponible en esta ficha | Terms del modelo base | GGUF alternativo en Hugging Face (matriz de importancia usada por Rumiii) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada a Mistral AI; los usuarios deben validar la fidelidad frente al modelo base.
- Las cuantizaciones de menor precisión (Q3_K_M y especialmente Q2_K) pierden calidad respecto al original; hay que probarlas en las tareas propias antes de confiar en ellas.
- Riesgo de alucinación: el modelo puede producir información incorrecta o inventada; es necesario verificar las salidas importantes.
- El razonamiento consume tokens de salida; hay que configurar `max_tokens` con margen suficiente para razonamiento y respuesta.
- Los idiomas concretos no están listados; solo se indica "aproximadamente 50".
- Licencia: términos del modelo base. Las empresas de Model-as-a-Service y las organizaciones con ingresos anuales superiores a 1.000 millones de dólares necesitan un acuerdo separado con Mistral.
- Los archivos se generaron con un commit concreto de llama.cpp; se requiere ese commit o uno posterior para garantizar compatibilidad.
- La entrada de imagen requiere servidor con `mmproj` o la opción `-hf`.

## Enlaces

- Conversión GGUF: https://huggingface.co/Rumiii/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantización alternativa con matriz de importancia: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: LICENSE.md (en el repositorio de la conversión)
