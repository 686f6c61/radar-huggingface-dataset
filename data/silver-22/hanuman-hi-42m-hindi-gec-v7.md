# silver-22/hanuman-hi-42m-hindi-gec-v7

## Resumen

hanuman-hi-42m-hindi-gec-v7 es un ajuste fino completo del modelo base ashishpatel26/hanuman-hi-42m, un modelo causal de 42 millones de parametros orientado a hindi, especializado en correccion gramatical de errores (GEC, grammatical error correction) en hindi. Lo desarrolla el usuario silver-22 y se publica bajo licencia Apache 2.0. El modelo resuelve un problema concreto: dado un texto en hindi con errores gramaticales, ortograficos o de concordancia, generar la version corregida.

El modelo emplea una arquitectura transformer causal de tipo Llama con 42.082.816 parametros, pesos en fp32 y un tokenizador SentencePiece propio que se distribuye en el repositorio (no hay tokenizer de Hugging Face). El contexto efectivo es el de la arquitectura base, que no se documenta en la informacion disponible. La relevancia actual radica en que ofrece una solucion ligera y desplegable en hardware modesto para una tarea de nicho, el GEC en hindi, con un formato de prompt sencillo y una puerta opcional de decision (LM-gain gate) para filtrar ediciones dudosas.

El modelo se entreno con una combinacion de datos reales (5.255 pares de HiWikiEdits) y datos sinteticos generados en cada paso, con una perdida ponderada x3 sobre los tokens que difieren del original. El checkpoint publicado corresponde al paso 1600, seleccionado por metricas de generacion, no por perdida de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (LlamaForCausalLM) |
| Parametros totales | 42.082.816 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de tipo Llama, con 42 millones de parametros, derivado del modelo base ashishpatel26/hanuman-hi-42m (commit f998d86b0d). El ajuste fino fue completo, en fp32, usando autocast fp16 solo en el paso forward/backward. El tokenizador es un modelo SentencePiece (`spm.model`) que debe usarse directamente, con el token de fin de secuencia en el id 3.

El entrenamiento combino datos reales y sinteticos: 5.255 pares de entrenamiento del release Hindi GEC (tier `all`, derivados de HiWikiEdits a partir de revisiones de Wikipedia, deduplicados y sin solapamiento con valid/dev/test) y, en cada paso, un lote nuevo compuesto al 30% por pares reales y al 70% por pares sinteticos generados corrompiendo 45.024 frases limpias (40.000 de Wikipedia en hindi, CC BY-SA) con 1-3 errores de concordancia, matras/ortografia, confusiones aprendidas de las ediciones reales, palabras funcionales eliminadas/duplicadas/insertadas y swaps adyacentes; cerca del 12% quedaron sin cambios. La perdida es entropia cruzada sobre el destino y `</s>`, con peso x3 para los tokens que difieren del origen. Optimizador AdamW, lr 2e-05, warm-up 150, cosine a 0.1x, batch 64, weight decay 0.01, grad-clip 1.0, semilla 42. La seleccion de checkpoints se hizo por metricas de generacion (F0.5 de edicion sobre 400 frases de validacion y 300 de IndiGEC-dev, menos la tasa de ediciones sobre 120 frases ya correctas) cada 200 pasos, no por perdida de validacion. Se detuvo por early stop a los 2.800 pasos (9 minutos); el modelo publicado es el del paso 1600, con puntuacion +0.0553 (copiar la entrada puntua +0.0000). Incluye un `gate.json` con una puerta LM-gain opcional: se conservan las ediciones solo si log p(edit) - log p(copy) > 1.0 nats, ajustada sobre los conjuntos de seleccion (+0.0350 de puntuacion).

## Capacidades

- Generacion de texto causal en hindi con formato de prompt especifico (`<hi>हिंदी व्याकरण सुधारें।`, seguido de `अशुद्ध:` y `शुद्ध:`).
- Correccion gramatical de errores en hindi: concordancia, matras/ortografia, confusiones, palabras funcionales y swaps adyacentes.
- Generacion determinista con `do_sample=False` y parada en el token id 3 (`</s>`).
- Puerta opcional de decision (LM-gain gate) para filtrar ediciones de baja confianza.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso (no documentado).
- No soporta vision ni audio (no documentado).
- Multilingue: solo hindi (no disponible para otros idiomas).

## Casos de uso

- Correccion de textos en hindi en produccion editorial: el modelo recibe una frase con errores y devuelve la version corregida, con la puerta LM-gain activada para reducir falsos positivos en frases ya correctas.
- Preprocesado de corpus en hindi: normalizar textos de Wikipedia o de fuentes web antes de alimentar pipelines de NLP, aprovechando que el modelo se entreno sobre revisiones de Wikipedia.
- Asistencia a correctores humanos: integrar el modelo como sugeridor de ediciones en herramientas de revision, mostrando la edicion propuesta y permitiendo aceptarla o rechazarla.
- Filtrado de calidad en datasets: detectar y corregir errores de concordancia y ortografia en grandes volumenes de texto hindi antes de usarlos para entrenar otros modelos.
- Despliegue en hardware modesto: al tener 42 millones de parametros en fp32, cabe en GPU de consumo y en CPU, lo que permite ejecutarlo en entornos con recursos limitados.
- Prototipado rapido de GEC: servir de linea base ligera para experimentos de correccion gramatical en hindi antes de escalar a modelos mayores.
- Moderacion de contenido textual: normalizar y corregir mensajes de usuario en hindi antes de pasarlos a un clasificador o a un sistema de respuesta automatica.

## Benchmarks y rendimiento

Resultados en conjuntos retenidos (nunca usados para ninguna decision; referencia unica, a nivel de palabra):

| Conjunto | Copiar la entrada | Este modelo | Con puerta |
|---|---|---|---|
| HiWikiEdits valid remainder (n=409) | GLEU 71.2 / F0.5 0.000 | GLEU 70.5 / F0.5 0.215 | GLEU 72.4 / F0.5 0.249 |
| IndiGEC dev remainder (n=788) | GLEU 26.1 / F0.5 0.000 | GLEU 31.8 / F0.5 0.094 | GLEU 30.1 / F0.5 0.080 |

Porcentaje de las 120 frases de sonda ya correctas que el modelo modifico: 35,8%. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 170 MB en fp32 (42 millones de parametros x 4 bytes), mas el espacio de activaciones y del tokenizador.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 4090, A100, H100 y tambien en GPU de gama baja.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090) y en CPU.
- Opciones de despliegue: transformers (LlamaForCausalLM), text-generation-inference (el modelo esta etiquetado como endpoints_compatible), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado en la informacion disponible).
- Latencia y throughput estimados: no disponibles; el entrenamiento completo tardo 9 minutos en el hardware del autor, lo que sugiere inferencia muy rapida, pero no se publican cifras de latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Tarea |
|---|---|---|---|---|
| hanuman-hi-42m-hindi-gec-v7 | 42 M | no disponible | Apache 2.0 | GEC en hindi |
| ashishpatel26/hanuman-hi-42m (base) | 42 M | no disponible | no disponible | LM causal en hindi |
| Modelos GEC multilingues de mayor tamano | no disponible | no disponible | no disponible | GEC multilingue |

No se conocen alternativas directas de GEC en hindi con las que comparar parametros, contexto y rendimiento a partir de la informacion disponible.

## Limitaciones y advertencias

- Modelo pequeno (42 M) entrenado en parte con errores sinteticos: puede sobrecorregir, no detectar errores o cambiar el significado de la frase.
- Tasa de modificacion del 35,8% sobre frases ya correctas, lo que indica una tendencia a editar texto que no lo necesita; se recomienda usar la puerta LM-gain para mitigarlo.
- Las puntuaciones basadas en una unica referencia infravaloran correcciones alternativas validas.
- Solo soporta hindi; no se documenta soporte para otros idiomas.
- No hay tokenizer de Hugging Face: es obligatorio usar el `spm.model` del repositorio y el token id 3 como fin de secuencia.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento derivados de Wikipedia (HiWikiEdits y Wikipedia en hindi, CC BY-SA) pueden imponer terminos adicionales que el autor menciona como "upstream terms apply".
- No se documentan sesgos especificos; al entrenarse sobre revisiones de Wikipedia, puede heredar los sesgos de esa fuente.
- Riesgo de alucinacion en la generacion: al ser un modelo causal, puede producir texto no presente en la entrada si la generacion no se limita adecuadamente.
- Revisar las salidas antes de usarlas en produccion, tal como advierte el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silver-22/hanuman-hi-42m-hindi-gec-v7
- Modelo base: https://huggingface.co/ashishpatel26/hanuman-hi-42m
