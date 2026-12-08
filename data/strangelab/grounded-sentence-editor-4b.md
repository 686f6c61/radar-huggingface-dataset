# strangelab/grounded-sentence-editor-4b

## Resumen

Grounded Sentence Editor 4B es un adaptador LoRA de tipo PEFT desarrollado por strangelab que se monta sobre el modelo base Qwen/Qwen3.5-4B. Su funcion no es generar texto libre, sino editar borradores en ingles eliminando oraciones completas que contienen afirmaciones no respaldadas por unas notas verificadas. El modelo marca que frases deben retirarse cuando introducen promesas, resultados o conclusiones sin soporte documental, y el runner incluido devuelve los numeros de frase afectados junto con el parrafo revisado.

El modelo resuelve un problema concreto de flujo editorial: garantizar que un texto publico no contenga afirmaciones no verificadas. Para ello se entrena sobre ejemplos de escritura de servicio publico con licencia CC0 emparejados con notas verificadas, incluyendo casos de afirmaciones soportadas, no soportadas y mixtas. La ventana de trabajo es de 1.024 tokens y el alcance esta limitado a un parrafo de entre dos y diez frases.

Es relevante por su enfoque estrecho y medible: en lugar de un corrector generico, ofrece una funcion acotada con resultados de evaluacion en conjuntos retenidos y una comparacion directa contra los modelos base sin adaptar. El adaptador ocupa unos 0,1 GB y anade 30.474.240 parametros entrenables de rango 16 sobre un backbone de 4.205.751.296 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer Qwen3.5-4B |
| Parametros totales | 4.205.751.296 (backbone) + 30.474.240 (adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado durante dos epocas sobre el backbone Qwen3.5-4B en la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. El adaptador y el modelo base comparten licencia Apache 2.0. La tarea es de clasificacion y edicion a nivel de frase: el modelo recibe un borrador y un array de notas verificadas, y devuelve que oraciones deben eliminarse por contener afirmaciones no respaldadas.

El conjunto de entrenamiento consta de 691 ejemplos que emparejan escritura de servicio publico con atribucion CC0 con notas verificadas, incluyendo ejemplos de afirmaciones soportadas, no soportadas y mixtas, y 42 eliminaciones comprobadas extraidas de borradores generados reales. La preparacion y verificacion de los ejercicios se realizo de forma privada con GPT-OSS 20B. El conjunto de diagnostico de 90 ejemplos se mantuvo separado de la optimizacion. Las fuentes de datos proceden de archivos de 18F y Digital.gov.

## Capacidades

- Edicion de borradores en ingles mediante eliminacion de oraciones completas no respaldadas por notas verificadas.
- Deteccion de afirmaciones no soportadas, promesas y resultados sin respaldo documental.
- Identificacion de frases mixtas (que combinan hechos verificados con afirmaciones no soportadas).
- Salida con numeros de frase basados en uno y texto renderizado del parrafo revisado.
- Procesamiento de un parrafo de entre dos y diez frases dentro de 1.024 tokens.
- No realiza correcciones dentro de una frase, reescritura de prosa ni redaccion desde notas; esas tareas requieren un paso de edicion separado.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Revision editorial de comunicados de servicio publico: el modelo recibe el borrador y las notas verificadas y marca las frases con afirmaciones no respaldadas antes de la publicacion, reduciendo el riesgo de declaraciones no verificadas.
- Control de calidad en flujos de documentacion institucional: se integra como un paso intermedio que elimina oraciones con promesas o resultados no documentados, dejando el resto del parrafo intacto.
- Verificacion de borradores generados por IA: dado que el modelo se entreno con eliminaciones extraidas de borradores generados, sirve para auditar texto sintetico frente a fuentes verificadas antes de su difusion.
- Deteccion de frases mixtas en auditorias de contenido: senala oraciones que mezclan hechos verificados con afirmaciones no soportadas para que un editor humano decida como separarlas.
- Preprocesado en pipelines de publicacion: al devolver numeros de frase y texto renderizado, puede encadenarse con un revisor humano o con otro modelo que reescriba las frases marcadas.
- Evaluacion de factualidad en conjuntos de borradores: el runner permite procesar solicitudes JSON con `draft` y `notes`, util para medir la tasa de afirmaciones no soportadas en un corpus antes de publicarlo.

## Benchmarks y rendimiento

Resultados en conjuntos retenidos, comparando el editor con los modelos base sin adaptar (los modelos stock usaron sus mejores prompts de desarrollo y todos los brazos emplearon el mismo renderizador):

| Medida en retenido | Editor 4B | Qwen 4B stock | Qwen 9B stock |
|---|---:|---:|---:|
| Ediciones exactas, conjunto de archivo | 61/64 | 37/64 | 41/64 |
| Listo para publicar, revision ciega de archivo | 49/54 | 32/54 | 41/54 |
| Ediciones exactas, conjunto ficticio | 16/16 | 9/16 | 7/16 |
| Listo para publicar, revision ciega ficticia | 12/12 | 9/12 | 7/12 |

En el conjunto de archivo (64 borradores de servicio publico del Reino Unido: 24 con errores reales de redaccion, 12 con adiciones controladas, 18 controles limpios y 10 con afirmaciones mixtas) el editor realizo 41 eliminaciones correctas y una eliminacion extra, con una precision del 97,6%. Fallo dos eliminaciones solicitadas. La revision no encontro ningun hecho verificado perdido por eliminacion. El revisor ciego prefirio la prosa mas corta del Qwen 9B stock en tres casos en los que ambas salidas eran publicables.

En una comprobacion con Pangram 4.1 sobre dos pasajes retenidos autenticos, la proporcion de IA mostrada cayo del 15% al 0% en el primero y del 21% al 0% en el segundo tras la edicion. Pangram marco los cuatro escaneos como cortos y de menor certeza.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el backbone de 4.205 millones de parametros en precision completa requiere del orden de 8-9 GB solo para pesos, mas memoria para el adaptador y el contexto de 1.024 tokens.
- GPU verificada: NVIDIA L40S, empleada por los autores para validar el ejemplo en Linux con Python 3.12.
- El runner expone opciones explicitas `--device` para seleccionar el dispositivo.
- Cabe en GPU de consumo con cuantizacion adecuada, aunque no se documentan formatos de cuantizacion ni requisitos minimos.
- Despliegue: el ejemplo usa la libreria PEFT con el modelo base fijado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Grounded Sentence Editor 4B | 4,2B + 30,5M adaptador | 1.024 tokens | Edicion de factualidad por frase | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3.5-4B (stock) | 4,2B | no disponible | Modelo base de proposito general | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (stock) | ~9B | no disponible | Modelo base de proposito general | Apache 2.0 | Hugging Face |

Frente a los modelos base sin adaptar, el editor mejora de forma clara en ediciones exactas (61/64 frente a 37/64 y 41/64) y en publicabilidad tras revision ciega (49/54 frente a 32/54 y 41/54), ademas de ser perfecto en el conjunto ficticio (16/16). El Qwen 9B stock produce prosa mas corta en algunos casos, pero con menor precision en la tarea especifica.

## Limitaciones y advertencias

- Alcance limitado a un parrafo de entre dos y diez frases y a 1.024 tokens combinados de prompt y respuesta.
- Solo funciona en ingles.
- Puede dejar afirmaciones no soportadas sin marcar y, en ocasiones, eliminar una frase mixta que contiene hechos verificados presentes en otra parte del parrafo.
- No corrige dentro de una frase, no reescribe prosa ni redacta desde notas; requiere pasos de edicion adicionales.
- Asume que las notas cubren los hechos materiales; si las notas son incompletas, el modelo puede marcar afirmaciones validas como no soportadas.
- La salida necesita revision editorial humana antes de publicarse.
- Los resultados de Pangram se basan en dos pasajes y cuatro escaneos marcados como cortos y de menor certeza, por lo que no son concluyentes.
- Riesgo de alucinacion y sesgos: no documentados de forma especifica en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse en su propia licencia para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/grounded-sentence-editor-4b
- Modelo base Qwen3.5-4B (revision fijada): https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Archivo 18F: https://github.com/18F/18f.gsa.gov/tree/292605ab095af8e70e2087aca63c2319ce892a4c
- Licencia del archivo Digital.gov: https://github.com/GSA/digitalgov.gov/blob/4979583206d90ff1707b097454a9b169ca9e95e4/LICENSE.md
- GPT-OSS 20B: https://huggingface.co/openai/gpt-oss-20b
- Guia de creditos de Pangram: https://www.pangram.com/knowledge-hub/what-is-an-ai-detection-credit
