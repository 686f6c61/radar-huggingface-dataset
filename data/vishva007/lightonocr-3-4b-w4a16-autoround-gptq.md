# Vishva007/LightOnOCR-3-4B-W4A16-AutoRound-GPTQ

## Resumen

LightOnOCR-3-4B-W4A16-AutoRound-GPTQ es una version cuantizada a INT4 del modelo vision-lenguaje LightOnOCR-3-4B, desarrollado originalmente por LightOn (lightonai) y cuantizado por el usuario Vishva007 mediante Intel AutoRound. El modelo base es un VLM end-to-end construido sobre la arquitectura Qwen3.5, disenado especificamente para transcripcion de documentos de alta precision, comprension de layout, visual grounding y extraccion estructurada de figuras y tablas.

El problema que resuelve es el de la digitalizacion fiable de documentos: convierte imagenes de facturas, formularios, tablas y figuras en Markdown estructurado, y opcionalmente devuelve cajas delimitadoras normalizadas con etiquetas semanticas para cada componente del documento. La cuantizacion W4A16 reduce el peso del repositorio a unos 4 GB, lo que facilita su despliegue en GPUs de consumo y en servidores con vLLM.

La relevancia actual radica en que combina un modelo OCR de 4.500 millones de parametros con una cuantizacion de produccion (grupo 32, simetrica, 1.200 iteraciones, 512 muestras de calibracion) que preserva la torre de vision y el proyector multimodal en BF16 para evitar la degradacion del OCR y del grounding. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basada en Qwen3.5 (modelo base LightOnOCR-3-4B) |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configurado en el ejemplo de vLLM con `--max-model-len 8192`) |
| Tipos de cuantizacion | INT4 en pesos (W4A16), grupo 32, simetrica, AutoRound; torre de vision y proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato GPTQ/AutoGPTQ compatible con Marlin) |

## Arquitectura y entrenamiento

El modelo base LightOnOCR-3-4B es un VLM end-to-end sobre la arquitectura Qwen3.5, con una torre de vision y un proyector multimodal que conectan las representaciones visuales con el decodificador de lenguaje. Opera en dos modos: transcripcion plana (prompt vacio), que genera Markdown respetando el layout sin cajas delimitadoras, y modo grounding (prompt "grounding"), que emite cajas normalizadas en el rango [0, 1000] junto con etiquetas semanticas como text, title, table, image o chart para cada componente del documento.

La version de este repositorio aplica cuantizacion AutoRound de Intel con esquema W4A16: pesos en INT4 y activaciones en BF16, tamano de grupo 32, simetria estandar, 1.200 iteraciones de optimizacion y 512 muestras de calibracion con longitud de secuencia 4.096. La decision tecnica clave es `quant_nontext_module=False`, que mantiene la torre de vision y el proyector multimodal en BF16 para no degradar la precision del OCR ni de las coordenadas de grounding. El modelo esta optimizado para funcionar con el modo de razonamiento desactivado (etiquetas think deshabilitadas mediante `enable_thinking=False`).

## Capacidades

- Transcripcion de documentos a Markdown preservando la estructura de layout.
- Visual grounding: genera cajas delimitadoras normalizadas [0, 1000] con etiquetas semanticas (text, title, table, image, chart, etc.).
- Comprension de documentos: facturas, recibos, formularios y tablas.
- Extraccion estructurada de figuras y tablas.
- Procesamiento de imagenes y PDFs renderizados (recomendado 400 DPI, dimension maxima 2.048 px).
- Inferencia conversacional mediante plantilla de chat (pipeline image-text-to-text).
- Compatibilidad con vLLM y con la API compatible con OpenAI (`endpoints_compatible`).
- No se documenta soporte de tool calling, agentes ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de facturas y recibos: el modelo transcribe el documento completo a Markdown y, en modo grounding, devuelve la posicion de cada campo, lo que permite alimentar sistemas de contabilidad con datos estructurados.
- Extraccion de tablas de informes financieros: al preservar el layout y etiquetar los componentes como table, se pueden reconstruir tablas complejas sin post-procesado geometrico manual.
- Procesamiento de formularios administrativos: el grounding con etiquetas semanticas permite localizar y validar campos concretos antes de enviarlos a un sistema de gestion documental.
- Archivado y busqueda documental: la transcripcion a Markdown hace indexables documentos escaneados que antes solo existian como imagen, habilitando busqueda de texto completo sobre el archivo historico.
- Automatizacion de pipelines OCR en produccion: con vLLM y la cuantizacion W4A16 se puede servir el modelo con un consumo de memoria reducido y atender lotes de documentos con latencia controlada.
- Analisis de graficos y figuras en articulos o informes: el modo grounding identifica componentes etiquetados como chart o image, lo que facilita tareas de extraccion de datos de graficos.
- Digitalizacion de documentacion tecnica y manuales: la salida en Markdown respeta titulos y estructura, lo que simplifica la migracion a sistemas de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB solo para los pesos cuantizados en INT4; con overhead de activaciones en BF16, cache KV y procesamiento de imagenes a 2.048 px, se recomienda un minimo de 8-12 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegues de alta concurrencia con vLLM; RTX 4090 o RTX 3090 para uso individual y pruebas.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090), siempre que se ajuste la resolucion de imagen y la longitud de contexto.
- Opciones de despliegue: transformers (con `AutoModelForImageTextToText`), vLLM (recomendado con la variante LLM-Compressor o GPTQ), AutoGPTQ/Marlin. No se documenta soporte de llama.cpp u Ollama para esta variante.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| LightOnOCR-3-4B-W4A16-AutoRound-GPTQ | 4,54 mil millones | 8.192 tokens | INT4 W4A16 (AutoRound) | Apache 2.0 | OCR y grounding documental |
| LightOnOCR-3-4B (base) | 4,54 mil millones | no disponible | BF16 | Apache 2.0 | OCR y grounding documental |
| LightOnOCR-3-4B-W4A16-AutoRound (nativo) | 4,54 mil millones | 8.192 tokens | INT4 W4A16 (AutoRound) | Apache 2.0 | OCR y grounding documental |
| LightOnOCR-3-4B-W4A16-AutoRound-LLM-Compressor | 4,54 mil millones | 8.192 tokens | INT4 W4A16 (AutoRound) | Apache 2.0 | OCR y grounding documental |

Las alternativas de otros desarrolladores (por ejemplo, modelos OCR de la familia Qwen-VL o Donut) no aparecen en la informacion proporcionada, por lo que no se incluyen datos comparativos de rendimiento.

## Limitaciones y advertencias

- La cuantizacion INT4 puede introducir pequenas perdidas de precision en comparacion con el modelo base en BF16, aunque la preservacion de la torre de vision en BF16 mitiga el impacto en OCR y grounding.
- Riesgo de alucinacion en documentos con baja calidad de escaneo, ruido o tipografias no latinas; no hay datos publicados sobre tasas de error.
- La precision de las cajas delimitadoras depende de mantener la relacion de aspecto original de la imagen; estirar o deformar la imagen degrada el grounding.
- El modelo esta optimizado con el modo de razonamiento desactivado; forzar el modo thinking puede degradar la calidad de salida.
- Idiomas soportados no documentados; no se garantiza el rendimiento en alfabetos distintos del latino.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el modelo cuantizado.
- El repositorio pertenece a un usuario individual (Vishva007) y no al desarrollador original; conviene verificar la integridad de los pesos antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/LightOnOCR-3-4B-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Variante AutoRound nativa: https://huggingface.co/OpenTensorLab/LightOnOCR-3-4B-W4A16-AutoRound
- Variante GPTQ: https://huggingface.co/OpenTensorLab/LightOnOCR-3-4B-W4A16-AutoRound-GPTQ
- Variante LLM-Compressor para vLLM: https://huggingface.co/OpenTensorLab/LightOnOCR-3-4B-W4A16-AutoRound-LLM-Compressor
- Repositorio de Intel AutoRound: https://github.com/intel/auto-round
- Paper de AutoRound (arXiv 2309.05516): https://arxiv.org/abs/2309.05516
- Paper de referencia del modelo (arXiv 2601.14251): https://arxiv.org/abs/2601.14251
