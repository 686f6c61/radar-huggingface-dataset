# sidhrth/BI-One-1.2-E2B

## Resumen

BI One 1.2 E2B (identificador `sidhrth/BI-1.2`) es un modelo multimodal any-to-any desarrollado por Have an Idea (Better Intelligence) y publicado en Hugging Face. Se trata de un ajuste fino (LoRA) del modelo `google/gemma-4-E2B-it` de Google, orientado a ejecución local en dispositivos Android mediante el runtime `litert-lm`. El modelo incorpora modos de texto, visión y audio, así como razonamiento nativo con etiquetas think, y se distribuye como artefacto INT4 de aproximadamente 2,97 GB.

Su relevancia radica en su enfoque de "grounded RAG": está entrenado específicamente para responder con evidencia suministrada, citas verificables y abstención apropiada cuando no hay respaldo, con contratos de tool calling propios de la aplicación Android Better Intelligence. Según la model card, su evaluación interna reporta un 94,3% en el benchmark congelado de 1000 preguntas frente al 83,3% del modelo base, a costa de un ligero retroceso en identidad y conversación general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base `google/gemma-4-E2B-it`) |
| Parámetros totales | no disponible (modelo base con denominación E2B; recuento exacto no especificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la verificación de runtime se realizó con 2048 tokens) |
| Tipos de cuantización | INT4 (artefacto LiteRT-LM); ajuste LoRA en BF16 en las fases de entrenamiento |
| Idiomas soportados | en, hi, ml, ta, te, kn, bn, mr, gu, pa, ur, es, fr, de, ar, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | litert-lm (INT4, `BI-One-1.2-E2B-int4.litertlm`); safetensors en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y aplica un LoRA fresco sobre el modelo base (`r=32, alpha=64, dropout=0.05, lr=5e-5, 1 época, batch efectivo 32`), en lugar de continuar desde la versión anterior BI One 1.1. El entrenamiento usa enmascarado de pérdida estricto solo sobre los turnos del asistente (18,01% de tokens supervisados), lo que corrige la dilución de prompt de la versión 1.1 que causaba olvido en negativos duros y tool calling.

Los datos provienen de conjuntos con licencias compatibles con uso comercial registradas en `reports/dataset_licenses.json`: `hotpotqa/hotpot_qa` (cc-by-sa-4.0), `rajpurkar/squad_v2` (cc-by-sa-4.0), `ucinlp/drop` (cc-by-sa-4.0), `openai/gsm8k` (mit), `allenai/tulu-3-sft-personas-instruction-following` (odc-by), `HuggingFaceH4/ultrachat_200k` (mit), `glaiveai/glaive-function-calling-v2` (apache-2.0), además de datasets sintéticos propios (`bi11_ecosystem`, `bi12_synthetic`). La cobertura de entrenamiento incluye paquetes de evidencia JSON, selectores de pasajes, 17 patrones de distractores negativos duros, calibración para respuestas multiparte, defensa ante inyección de prompt, bloques de memoria local, planificación de consultas de búsqueda y razonamiento numérico programático. La model card indica una auditoría de contaminación con 0 elementos filtrados frente a los benchmarks de evaluación.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento nativo (etiquetas think).
- Multimodalidad: visión (280 tokens suaves) y audio (WAV mono a 16 kHz).
- RAG fundamentado con citas verificables y selección de pasajes (formato `Passage [1]`).
- Tool calling y function calling estructurado.
- Abstención calibrada ante evidencia insuficiente.
- Razonamiento numérico, de unidades y escalas.
- Generación de JSON estructurado.
- Multilingüe: 16 idiomas identificados, con cobertura destacada de hindi y lenguas indias (malayo, tamil, telugu, canarés, bengalí, maratí, guyaratí, panyabí, urdu) además de inglés, español, francés, alemán, árabe y portugués.
- Defensa ante inyección de prompt en contenido web no confiable.
- Bloques de memoria local (actualización y olvido).

## Casos de uso

- Asistente local en Android offline: el artefacto INT4 de 2,97 GB cabe en el presupuesto de RAM verificado (≤ 2.880 MiB pico en vista / visión) y funciona sin conectividad, por lo que es adecuado para dispositivos de gama media-alta con LoRA específicamente entrenado para los contratos de la app.
- RAG en dispositivo con citas: el modelo selecciona pasajes, emite citas válidas (100% en la evaluación INT4) y se abstiene cuando no hay evidencia (100%), lo que reduce afirmaciones no respaldadas (2,2%).
- Extracción estructurada de datos: genera JSON válido al 100% en las pruebas, útil para pipelines de ingesta o formularios.
- Transcripción y comprensión de audio en local: soporta WAV mono a 16 kHz, apto para notas de voz o asistencia en reuniones sin nube.
- Análisis de imágenes en móvil: describe o responde sobre capturas u fotos con 5/5 en las pruebas de visión del runtime.
- Atención al cliente off-line: con tool calling y memoria local, puede gestionar conversaciones multi-turno y guardar o borrar datos del usuario.
- Planificación de consultas de búsqueda: genera consultas de búsqueda a partir de preguntas complejas (HotpotQA), útil en agentes locales de búsqueda web.
- Comprensión multilingüe en el subcontinente indio: cubre hindi, malayo, tamil, telugu y otras lenguas con datos de entrenamiento y evaluación de 3/3 en pruebas multilingües.

## Benchmarks y rendimiento

La model card incluye resultados de evaluación interna (no benchmarks públicos estándar):

| Métrica | Gemma-4-E2B-it | BI 1.1 BF16 | BI 1.2 Pilot A BF16 | BI 1.2 INT4 LiteRT-LM |
|---|---:|---:|---:|---:|
| Frozen Eval (1000) | 83,3% | 61,7% | 94,3% | 93,3% (84/90) |
| Diagnóstico aislado (50q) | 78% | 56% | 90% | 78% |
| Precisión con evidencia suministrada | 73,4% | 44,8% | 91,8% | 90,0% |
| Relevancia de evidencia | 80,4% | 76,9% | 100,0% | 100,0% |
| Precisión multiparte | 43,3% | 65,0% | 78,3% | 100,0% |
| Citas válidas | 83,5% | 86,9% | 100,0% | 100,0% |
| JSON estructurado | 98,6% | 60,0% | 100,0% | 100,0% |
| Extracción numérica | 87,2% | 83,8% | 89,1% | 96,2% |
| Abstención apropiada | 81,0% | 36,2% | 100,0% | 100,0% |
| Tasa de afirmaciones no respaldadas | 4,3% | 21,8% | 1,2% | 2,2% |
| Conversación general | 100,0% | 100,0% | 100,0% | 100,0% |

## Requisitos de hardware

- VRAM/RAM estimada: pico en runtime LiteRT-LM con contexto 2048: 1.958,0 MiB (texto), 2.297,15 MiB (audio), 2.707,88 MiB (visión), dentro del presupuesto de 2.880 MiB.
- Tamaño del artefacto: 2.967.568.384 bytes (~2,97 GB).
- GPU recomendadas: no disponible en la información proporcionada; el objetivo es ejecución en dispositivo Android.
- Cabe en GPU de consumo: no se especifica en la información disponible.
- Opciones de despliegue: runtime `litert-lm` (Android / Google Play); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BI One 1.2 E2B | no disponible | no disponible | Apache-2.0 | Hugging Face, litert-lm | Base Gemma-4-E2B-it + LoRA, INT4 |
| Gemma-4-E2B-it | no disponible | no disponible | Apache-2.0 | Google | Modelo base, evaluación propia 83,3% |
| BI One 1.1 E2B | no disponible | no disponible | Apache-2.0 | Hugging Face (versión anterior) | Versión previa, 61,7% en frozen eval |

## Limitaciones y advertencias

- Resta mental de días en calendarios de varios meses: se recomienda delegar en la herramienta determinista `date_difference`.
- Identidad: 0/2 en la prueba de identidad sobre BI 1.1 (fraseo de identidad débil).
- Validación física pendiente en dispositivo HONOR VKP-NX9.
- Las métricas de evalución son internas, no de benchmarks públicos estándar; la Frozen Eval en INT4 se reporta sobre 84/90, no sobre las 1000 preguntas.
- Riesgo de alucinación: la tasa de afirmaciones no respaldadas es del 2,2% en INT4, pero persiste.
- El artefacto requiere verificar compatibilidad con el runtime `litert-lm` antes de importar.
- Licencia Apache-2.0 permite uso comercial, pero los datasets de entrenamiento incluyen componentes cc-by-sa-4.0 con obligaciones de atribución y licencia derivada.
- Contexto en pruebas limitado a 2048 tokens; el contexto máximo no se documenta.

## Enlaces

- Hugging Face: https://huggingface.co/sidhrth/BI-One-1.2-E2B
- Google Play (Better Intelligence): https://play.google.com/store/apps/details?id=com.aistudio.betterintelligence.mobile
- Sitio oficial: https://haveanidea.co/
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
