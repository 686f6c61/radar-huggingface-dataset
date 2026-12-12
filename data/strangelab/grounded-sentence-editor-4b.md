# strangelab/grounded-sentence-editor-4b

## Resumen

Grounded Sentence Editor 4B es un adaptador LoRA de edición de frases orientado a la eliminación de afirmaciones no respaldadas por notas verificadas. Lo desarrolla strangelab y se publica bajo licencia Apache-2.0. El modelo parte del backbone de texto Qwen3.5-4B (4.205.751.296 parámetros) y añade 30.474.240 parámetros LoRA de rango 16, entrenados durante dos épocas sobre 691 ejemplos. Su función concreta es recibir un borrador corto en inglés junto con un conjunto de notas verificadas y devolver los índices (base uno) de las frases completas que deben eliminarse, además del párrafo editado.

El modelo aborda un problema recurrente en la generación aumentada por recuperación y en la redacción asistida: distinguir entre frases totalmente respaldadas, totalmente no respaldadas y frases mixtas que combinan hechos verificados con afirmaciones sin soporte. Frente a clasificadores de factualidad a nivel de frase como MiniCheck RoBERTa Large o los modelos Horizon Hallucination Guard, el editor opera a nivel de frase completa dentro de un párrafo de entre dos y diez frases, con un límite de 1.024 tokens para prompt y respuesta.

Su relevancia actual radica en el rendimiento reportado: 61 de 64 ediciones exactas en borradores retenidos de servicio público, frente a 48 de MiniCheck, 46 de Horizon Base y 41 de Qwen3.5-9B sin ajustar. Además, preserva los 18 borradores limpios del conjunto de evaluación. El adaptador pesa 116 MiB y se distribuye en formato safetensors mediante la librería PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA de rango 16 |
| Parametros totales | 4.205.751.296 (backbone) + 30.474.240 (adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens para prompt y respuesta combinados (límite operativo del flujo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), backbone Qwen3.5-4B en formato original |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 16, 30.474.240 parámetros entrenables) montado sobre el backbone de texto Qwen3.5-4B, un transformer decoder-only de 4.205.751.296 parámetros. El adaptador se entrenó durante dos épocas sobre 691 ejemplos que emparejan escritura de servicio público atribuida bajo CC0 con notas verificadas y frases etiquetadas como respaldadas, no respaldadas y mixtas. El conjunto incluye 42 eliminaciones verificadas procedentes de borradores generados reales. Se empleó GPT-OSS 20B autoalojado como apoyo para preparar y verificar los ejercicios, y otros 90 ejemplos se reservaron como diagnóstico.

La tarea se formula como una edición a nivel de frase completa: el modelo señala frases para eliminar y un runner externo devuelve sus índices base uno y el párrafo editado. El alcance está deliberadamente restringido a borradores cortos en inglés con notas completas, y el autor recomienda un paso de edición separado para correcciones intra-frase, reescrituras amplias y redacción desde notas. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Edición de frases completa: identifica y elimina frases no respaldadas por las notas verificadas proporcionadas.
- Detección de frases mixtas: señala frases que combinan hechos verificados con afirmaciones sin soporte, aunque en esos casos puede requerir revisión humana.
- Preservación de borradores limpios: no introduce eliminaciones en textos sin errores (18 de 18 en el conjunto de evaluación).
- Salida estructurada: devuelve los índices base uno de las frases eliminadas y el párrafo editado.
- Procesamiento de párrafos de dos a diez frases dentro de un límite de 1.024 tokens.
- Ámbito monolingüe: solo inglés.
- No cubre correcciones intra-frase, reescrituras amplias ni redacción desde notas.

## Casos de uso

- Verificación factual en pipelines RAG: tras generar una respuesta a partir de documentos recuperados, el editor compara el borrador con las notas fuente y elimina las frases sin respaldo antes de publicar, reduciendo alucinaciones en respuestas de atención al cliente o documentación técnica.
- Moderación de contenido generado en servicios públicos: en la redacción de guías administrativas o comunicados, el modelo elimina afirmaciones no verificadas (por ejemplo, resultados de un programa piloto) manteniendo intactas las cifras y frases respaldadas.
- Revisión editorial automatizada: integrado en un flujo de publicación, señala frases que deben eliminarse de borradores cortos redactados por humanos o por modelos, con índices precisos para que un revisor aplique los cambios.
- Auditoría de resúmenes generados: al resumir documentos largos, el editor comprueba cada frase del resumen contra las notas extraídas del original y elimina las que no tienen soporte, útil en dominios regulados.
- Control de calidad en generación asistida por notas: en herramientas de redacción que parten de apuntes verificados, el modelo actúa como paso final para garantizar que solo se afirman hechos presentes en las notas.
- Detección de alucinaciones en evaluación de modelos: sirve como componente de un arnés de evaluación que mide la fidelidad factual de las salidas de otros modelos frente a fuentes de referencia, dado su rendimiento reportado frente a clasificadores dedicados.

## Benchmarks y rendimiento

Los resultados provienen de la model card y miden edición de frase completa en borradores retenidos (64 borradores de servicio público) y en un conjunto ficticio de 16 casos.

| Modelo | Ediciones exactas (archivo) | Errores reales corregidos | Borradores limpios preservados | Ediciones exactas (ficticio) |
|---|---:|---:|---:|---:|
| Grounded Sentence Editor 4B | 61/64 | 22/24 | 18/18 | 16/16 |
| MiniCheck RoBERTa Large | 48/64 | 11/24 | 18/18 | 11/16 |
| Horizon Hallucination Guard Base | 46/64 | 9/24 | 18/18 | 10/16 |
| Horizon Hallucination Guard Small | 44/64 | 7/24 | 18/18 | 10/16 |
| Stock Qwen3.5-9B | 41/64 | 17/24 | 12/18 | 7/16 |
| Stock Qwen3.5-4B | 37/64 | 15/24 | 11/18 | 9/16 |

Precisión reportada: 41 eliminaciones correctas y una eliminación extra sobre el archivo, para un 97,6 % de precisión, con dos eliminaciones omitidas. En revisión ciega, 49 de 54 salidas elegibles se valoraron como listas para publicar, frente a 32 de 54 para Qwen 4B sin ajustar y 41 de 54 para Qwen 9B. En el conjunto ficticio, 12 de 12 salidas elegibles se valoraron como listas. Dos comprobaciones descriptivas con Pangram 4.1 mostraron que la proporción de texto marcado como IA pasó del 15 % al 0 % y del 21 % al 0 % en dos borradores auténticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 116 MiB y el backbone Qwen3.5-4B requiere memoria adicional según precisión (no cuantificada en la información disponible).
- GPU recomendadas: el ejemplo de la model card se verificó en una NVIDIA L40S; no se detallan otras GPU recomendadas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el flujo oficial usa `huggingface_hub` y un script `editor.py` con soporte de `--device cuda`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Ediciones exactas (archivo) | Licencia |
|---|---|---:|---|---:|---|
| Grounded Sentence Editor 4B | LoRA sobre Qwen3.5-4B | 4,2B + 30,5M | 1.024 tokens (flujo) | 61/64 | Apache-2.0 |
| MiniCheck RoBERTa Large | Clasificador de factualidad | No disponible | No disponible | 48/64 | No disponible |
| Horizon Hallucination Guard Base | Clasificador de alucinaciones | No disponible | No disponible | 46/64 | No disponible |
| Stock Qwen3.5-9B | LLM generalista | 9B (aprox.) | No disponible | 41/64 | No disponible |

## Limitaciones y advertencias

- Solo admite inglés; no se ha validado en otros idiomas.
- El alcance se limita a borradores cortos (dos a diez frases) y a un máximo de 1.024 tokens entre prompt y respuesta.
- Solo realiza eliminaciones de frase completa: no corrige errores intra-frase, no reescribe y no redacta desde notas.
- Puede eliminar una frase mixta que contenga un hecho verificado junto a una afirmación sin soporte; el autor recomienda revisar las eliminaciones propuestas en esos casos.
- Riesgo de eliminaciones extra: se documenta un caso de eliminación adicional en el conjunto de archivo, aunque los hechos verificados permanecían en otra parte del párrafo.
- No se reportan análisis de sesgos; el entrenamiento se basa en escritura de servicio público estadounidense (archivo 18F y Digital.gov), lo que puede introducir sesgos de dominio y estilo.
- Las comprobaciones con Pangram son solo dos casos descriptivos y no constituyen una validación general de detección de IA.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del backbone Qwen3.5-4B para uso comercial en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/grounded-sentence-editor-4b
- Pesos del adaptador: https://huggingface.co/strangelab/grounded-sentence-editor-4b/resolve/main/adapter_model.safetensors?download=true
- Resultados legibles por máquina: benchmark-results.json (referenciado en la model card)
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- MiniCheck RoBERTa Large: https://huggingface.co/lytang/MiniCheck-RoBERTa-Large/tree/74c8919647e61ed0f71bc177d94f10930f090068
- Horizon Hallucination Guard Base: https://huggingface.co/Horizon-Labs/hallucination-guard-base/tree/f2b5fe364a78f7d4f171c08a534e998f98dc966f
- Horizon Hallucination Guard Small: https://huggingface.co/Horizon-Labs/hallucination-guard-small/tree/de598b4cc414e19b3572160b1aa02e874a5b6a82
- Archivo 18F: https://github.com/18F/18f.gsa.gov/tree/292605ab095af8e70e2087aca63c2319ce892a4c
- Guía de créditos de Pangram: https://www.pangram.com/knowledge-hub/what-is-an-ai-detection-credit
