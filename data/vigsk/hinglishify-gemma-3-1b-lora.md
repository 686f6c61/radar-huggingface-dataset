# vigsK/hinglishify-gemma-3-1b-lora

## Resumen

Hinglishify-Gemma-3-1B-LoRA es un ajuste fino mediante LoRA del modelo google/gemma-3-1b-it, desarrollado por el usuario vigsK dentro del proyecto HINGLISHIFY. Su tarea es la transliteracion entre escritura romanizada (hinglish) y escritura devanagari del hindi: cambia las letras, no traduce. Es decir, convierte "kl mil rhe h" a su equivalente en devanagari y viceversa, manteniendo la lengua original.

El modelo parte de la arquitectura Gemma 3 de 1.000 millones de parametros en su variante instruct y anade un adaptador LoRA de rango 32 entrenado durante 3 pasadas sobre datos derivados del conjunto Dakshina (parte hindi). Es relevante porque aborda un problema practico muy comun en aplicaciones de mensajeria y redes sociales en India: la coexistencia de texto hindi escrito en alfabeto latino con abreviaturas y errores ortograficos, que los modelos multilingues genericos suelen manejar con dificultad.

El autor advierte de que este checkpoint (run F del registro de experimentos) es un modelo intermedio: existe una version completa, Hinglishify-Gemma-3-1B-Full, entrenada con todos los parametros y mas datos, que obtiene mejores resultados. La licencia es la Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only) con adaptador LoRA de rango 32 sobre google/gemma-3-1b-it |
| Parametros totales | 1.000 millones (modelo base); adaptador LoRA de 104 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea float32) |
| Idiomas soportados | hindi (hi) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers); carpeta `lora/` con solo los cambios entrenados |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA (rank 32) sobre el modelo original google/gemma-3-1b-it, realizado en 3 pasadas. El mejor paso (4.347) se selecciono sobre validacion. Todos los datos provienen de la parte hindi del conjunto Dakshina (Roark et al., 2020): los datos de entrenamiento del run C, una copia abreviada por reglas de las frases Roman → Hindi (por ejemplo, `nahi` → `nhi`) y hasta 5.000 frases cotidianas de Wikipedia por pasada, donde cada palabra romanizada es una grafia documentada en Dakshina.

La tarea objetivo es puramente transliteracion, no traduccion. El entrenamiento privilegia texto romanizado en minusculas, por lo que el autor recomienda introducir la entrada en minusculas. El repo incluye ademas `word_counts.json`, generado a partir del texto hindi de Wikipedia de Dakshina (licencia CC BY-SA 4.0), que ayuda a desambiguar entre cuatro respuestas candidatas para una palabra romanizada individual.

## Capacidades

- Transliteracion Roman → Hindi (alfabeto latino a devanagari) mediante el prefijo "Roman to Hindi: ...".
- Transliteracion Hindi → Roman (devanagari a alfabeto latino) mediante el prefijo "Hindi to Roman: ...".
- Manejo de abreviaturas y grafias acortadas frecuentes en mensajeria (por ejemplo, `kl mil rhe h`).
- Generacion de texto conversacional en formato chat (apply_chat_template).
- Procesamiento por lotes de frases, segun la model card.
- No traduce: conserva la lengua, solo cambia los caracteres.
- No se documentan tool calling, agentes, vision ni audio.

## Casos de uso

- Normalizacion de mensajes de chat: convertir mensajes escritos en hinglish a devanagari para almacenarlos o analizarlos en sistemas que esperan escritura hindi canonica, con la ventaja de que el modelo esta entrenado especificamente con grafias abreviadas.
- Transliteracion inversa para interfaces: pasar texto hindi en devanagari a alfabeto latino para usuarios que leen hindi pero escriben en un teclado QWERTY, un escenario habitual en redes sociales y mensajeria en India.
- Enriquecimiento de corpus: generar pares de transliteracion para aumentar datasets de entrenamiento de modelos de procesamiento de lengua hindi o de reconocimiento de texto romanizado.
- Busqueda y recuperacion: indexar contenido en hinglish y consultar en devanagari (o al contrario) mediante una capa de transliteracion previa al motor de busqueda.
- Moderacion de contenido: normalizar texto romanizado a devanagari antes de aplicar filtros o clasificadores entrenados en hindi.
- Procesamiento de formularios y entradas de usuario: homogeneizar la escritura de nombres, direcciones o mensajes libres en aplicaciones con usuarios hindiparlantes antes de persistir los datos.
- Evaluacion academica de tecnicas de transliteracion con LoRA sobre modelos pequenos: el proyecto publica codigo, registro de experimentos y metricas comparativas en GitHub.

## Benchmarks y rendimiento

Metricas de tasa de error a nivel de palabra (WER, menor es mejor) y coincidencia exacta (mayor es mejor), ignorando mayusculas y puntuacion:

| Prueba | Run C (anterior) | Run E (anterior) | Este modelo | Modelo Full |
|---|---|---|---|---|
| 30 mensajes de chat tal como se escriben, WER ↓ | 33,7 | 21,8 | 16,8 | 10,4 |
| Los mismos mensajes con ortografia limpia, WER ↓ | 9,4 | 9,9 | 10,4 | 5,4 |
| 50 mensajes con jerga y muy cortos, WER ↓ | 44,6 | 24,8 | 19,8 | 12,8 |
| 508 frases de validacion acortadas, WER ↓ | 28,1 | 20,6 | 17,8 | 9,8 |
| Test Roman → Hindi en frases, WER ↓ | 19,3 | 18,5 | 15,8 | 9,5 |
| Test Hindi → Roman en frases, WER ↓ | 27,8 | 28,2 | 29,0 | 24,2 |
| Test Roman → Hindi en palabras, coincidencia exacta ↑ | 50,1 | 48,2 | 47,7 | 53,4 |
| Test Hindi → Roman en palabras, coincidencia exacta ↑ | 63,7 | 65,9 | 63,2 | 71,6 |

Notas del autor: los cuatro modelos usan recuento de palabras para palabras romanizadas sueltas y ninguno usa los arreglos auxiliares; los resultados de test se calcularon cuando run C fue elegido provisionalmente como modelo final; los conjuntos de frases acortadas se generaron por reglas, por lo que sus cifras son algo optimistas.

## Requisitos de hardware

- El modelo base tiene 1.000 millones de parametros; el ejemplo de la model card carga los pesos en float32, lo que requiere aproximadamente 4 GB de memoria solo para los pesos.
- GPU de gama consumer como RTX 4090, RTX 3090 o similares pueden ejecutar el modelo con holgura en float32; el autor menciona haber probado en Kaggle T4 (16 GB), donde el modelo funciona pero con menor margen y velocidad.
- No se proporcionan estimaciones de latencia ni throughput.
- Opcion de despliegue directa con transformers usando los pesos safetensors; la model card no documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Requisito importante de la model card: mantener `attn_implementation="eager"`, ya que la atencion por defecto dio respuestas incorrectas en algunos lotes sobre una T4.
- La carpeta `lora/` (104 MB) permite aplicar el adaptador sobre el modelo original Gemma con libraries compatibles con LoRA.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | WER Roman → Hindi (test) | Licencia |
|---|---|---|---|---|
| Hinglishify-Gemma-3-1B-LoRA (este) | 1B + LoRA r32 | Transliteracion Roman ↔ Hindi | 15,8 | Gemma Terms of Use |
| Hinglishify-Gemma-3-1B-Full | 1B (fine-tuning completo) | Transliteracion Roman ↔ Hindi | 9,5 | Gemma Terms of Use |
| google/gemma-3-1b-it (base) | 1B | Generacion de texto / chat multilingue | no disponible | Gemma Terms of Use |

No se dispone de datos de benchmarks de otros modelos comparables de transliteracion en la informacion proporcionada.

## Limitaciones y advertencias

- Las palabras romanizadas individuales y las frases Hindi → Roman rinden algo peor que en el run C anterior.
- Puede quedarse atascado y repetirse en frases largas: se documento en 7 de cada 10.000 frases de test.
- Los conjuntos de chat empleados son pequenos, no proceden de conversaciones reales y ya habian sido revisados antes de construir este modelo, lo que puede inflar las metricas.
- Las grafias abreviadas del entrenamiento se generaron por reglas, no se recogieron de chats reales.
- El ingles, los nombres propios y las palabras poco frecuentes suelen salir incorrectos.
- El modelo esta pensado solo para hindi; puede cometer errores y debe verificarse la salida antes de usarla en contextos importantes.
- Uso comercial sujeto a las Gemma Terms of Use, incluidas las restricciones de la seccion 3.2 y la Prohibited Use Policy.
- Los ficheros de pesos difieren del original google/gemma-3-1b-it por el ajuste fino descrito.
- `word_counts.json` deriva de texto de Wikipedia en hindi de Dakshina (CC BY-SA 4.0) y tiene la misma licencia, por lo que su reutilizacion debe respetar las condiciones de atribucion y comparticion.

## Enlaces

- Hugging Face: https://huggingface.co/vigsK/hinglishify-gemma-3-1b-lora
- Modelo Full: https://huggingface.co/vigsK/hinglishify-gemma-3-1b-full
- Demo en Spaces: https://huggingface.co/spaces/kv590/hinglishify
- Codigo y evaluacion: https://github.com/vigsK/hinglishify
- Conjunto Dakshina: https://github.com/google-research-datasets/dakshina
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
