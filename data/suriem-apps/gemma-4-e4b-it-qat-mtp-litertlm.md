# suriem-apps/gemma-4-E4B-it-qat-mtp-litertlm

## Resumen
`suriem-apps/gemma-4-E4B-it-qat-mtp-litertlm` es una conversión no oficial del modelo Gemma 4 E4B en su variante instruction-tuned con quantisation-aware training (QAT), empaquetada en formato `.litertlm` para ejecución on-device mediante LiteRT-LM (el runtime de Google para inferencia en dispositivos). El modelo base es `google/gemma-4-E4B-it-qat-q4_0-unquantized`, y el autor (Suriem Apps) incluye además el rascunhador MTP (multi-token prediction) de Google para habilitar decodificación especulativa y acelerar la generación.

El paquete pesa aproximadamente 4,7 GB y contiene los pesos de texto comprimidos en int4 con bloques de 32 (`dynamic_wi4b32_afp32`), los módulos de visión y audio en int8, y el rascunhador MTP. Está orientado a apps Android y a despliegue en GPU o CPU mediante LiteRT-LM, y soporta inglés y portugués.

Su relevancia radica en ser un ejemplo de empaquetado de un modelo multimodal de tamaño medio (E4B, aproximadamente 4 mil millones de parámetros efectivos) para inferencia local en smartphones, con decodificación especulativa integrada y cuantización int4 calibrada mediante QAT para minimizar la pérdida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | no disponible (etiqueta E4B indica ~4B parámetros efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 en bloques de 32 (`dynamic_wi4b32_afp32`) para texto; int8 para visión y audio |
| Idiomas soportados | inglés (en), portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo único de 4.736.303.104 bytes (~4,7 GB) |

## Arquitectura y entrenamiento
El modelo deriva de `google/gemma-4-E4B-it-qat-q4_0-unquantized`, un checkpoint de Gemma 4 E4B instruction-tuned entrenado con quantisation-aware training (QAT) para que la cuantización a int4 en bloques de 32 produzca pérdida mínima de calidad. La conversión a `.litertlm` la realiza Suriem Apps de forma independiente, no Google, e incluye el rascunhador MTP (multi-token prediction) del repositorio `google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant` para decodificación especulativa.

La conversión se hizo con `--use_sdpa_composite=False` porque el conversor falla en la etapa MTP con el compuesto de atención para GPU; el propio autor advierte de que el archivo puede ser algo más lento en GPU que una conversión oficial. Los módulos de visión y audio se incluyen en int8 y solo se cargan cuando se usan. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades
- Generación de texto en inglés y portugués.
- Capacidad multimodal: visión y audio incluidos (int8), cargados bajo demanda.
- Decodificación especulativa mediante MTP, activable en la app para acelerar la generación; si se desactiva, el rascunhador no se carga.
- Ejecución on-device en GPU o CPU mediante LiteRT-LM.
- Compatible con apps Android que integren LiteRT-LM (por ejemplo, Suriem AI).
- No se documentan en la información disponible capacidades de tool calling, agentes, modo de razonamiento explícito ni contexto multilingüe más allá de inglés y portugués.

## Casos de uso
- Asistentes conversacionales locales en Android: el modelo puede ejecutarse en el propio dispositivo con LiteRT-LM, sin envío de datos a la nube, lo que es adecuado para aplicaciones de privacidad y baja latencia.
- Descripción de imágenes en el dispositivo: los módulos de visión en int8 permiten tareas de captioning o VQA local, cargándose solo cuando se necesitan y reduciendo el consumo de memoria en reposo.
- Transcripción y comprensión de audio local: los módulos de audio permiten resúmenes o consultas sobre grabaciones sin salir del dispositivo.
- Generación de texto acelerada en móvil: al activar MTP, la decodificación especulativa reduce el tiempo por token en escenarios de chat y autocompletado, donde la latencia percibida es crítica.
- Prototipado de apps LiteRT-LM: sirve como referencia de empaquetado `.litertlm` con QAT int4 y MTP para desarrolladores que quieran evaluar el runtime en GPU y CPU.
- Aplicaciones en portugués e inglés para mercados lusófonos: al cubrir ambos idiomas, es adecuado para asistentes locales en Brasil o Portugal.
- Inferencia offline en entornos sin conectividad: al ser un archivo único de 4,7 GB, puede distribuirse con la app y funcionar sin red.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: el archivo pesa ~4,7 GB; se necesita al menos ese espacio más overhead del runtime LiteRT-LM (no disponible en la información).
- GPU recomendadas: no disponible; el autor indica que funciona en GPU o CPU mediante LiteRT-LM, y advierte de una posible ralentización en GPU por `--use_sdpa_composite=False`.
- Cabe en dispositivos consumer: orientado a Android on-device, por lo que el objetivo son móviles con suficiente RAM; no se especifican modelos concretos.
- Opciones de despliegue: LiteRT-LM (runtime principal); apps compatibles como Suriem AI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor sugiere comparar con y sin MTP para medir la aceleración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| suriem-apps/gemma-4-E4B-it-qat-mtp-litertlm | ~4B (E4B) | no disponible | `.litertlm` | Apache 2.0 | Conversión no oficial con MTP y visión/audio int8 |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | ~4B (E4B) | no disponible | safetensors (checkpoint QAT) | Apache 2.0 | Modelo base oficial de Google, sin empaquetar para LiteRT-LM |
| google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant | no disponible | no disponible | no disponible | Apache 2.0 | Rascunhador MTP oficial incluido en este paquete |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas de la misma categoría (modelos on-device de ~4B).

## Limitaciones y advertencias
- Conversión no oficial: no es un producto de Google; el autor advierte de que puede ser más lento en GPU que un archivo oficial.
- La conversión usa `--use_sdpa_composite=False`, lo que puede afectar al rendimiento en GPU.
- Idiomas limitados a inglés y portugués; no se documenta soporte para castellano.
- No se documentan datos de sesgos, alucinación ni evaluación de seguridad en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Gemma 4 conviene revisar los términos del modelo base de Google.
- El tamaño de contexto no está documentado, lo que dificulta planificar aplicaciones con ventanas largas.
- El archivo es un único `.litertlm` de 4,7 GB; la distribución y el almacenamiento en dispositivos con poco espacio pueden ser problemáticos.
- El MTP debe activarse explícitamente en la app; si se desactiva, no se aprovecha la aceleración.

## Enlaces
- Hugging Face: https://huggingface.co/suriem-apps/gemma-4-E4B-it-qat-mtp-litertlm
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Rascunhador MTP: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized-assistant
