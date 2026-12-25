# XformAI-india/distilgpt2-xrt

## Resumen

distilgpt2-xrt es un paquete del checkpoint distilbert/distilgpt2 preparado por XformAI-india para el runtime propio XformAI (formato `.xrt`). Se trata de un modelo de generacion de texto (continuacion, sin formato de chat) derivado del conocido distilgpt2 de Hugging Face, redistribuido en seis anchos de cuantizacion: 16, 8, 6, 5, 4 y 3 bits (`distilgpt2-q16.xrt` ... `distilgpt2-q3.xrt`).

El modelo base es un transformer decoder-only destilado a partir de GPT-2, pensado para tareas ligeras de continuacion de texto en entornos con recursos limitados. La relevancia de esta publicacion es sobre todo de empaquetado: permite ejecutar distilgpt2 dentro del runtime XformAI con distintos niveles de precision, a cambio de perder fidelidad en las cuantizaciones mas agresivas.

La informacion proporcionada no incluye detalles de arquitectura propios, datos de entrenamiento ni evaluaciones de benchmarks. La mayor parte de las especificaciones tecnicas derivan del modelo base heredado y deben tratarse como no verificadas en esta ficha cuando no aparecen en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base: distilbert/distilgpt2) |
| Parametros totales | no disponible (heredado de distilgpt2; estimado ~82M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits (paquetes `.xrt`: q16, q8, q6, q5, q4, q3) |
| Idiomas soportados | no disponibles (la model card solo menciona continuacion en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.xrt` (runtime XformAI); no se ofrecen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo es un paquete de distilgpt2, un transformer decoder-only destilado a partir de GPT-2. La model card no describe el proceso de destilacion ni el dataset de entrenamiento original; simplemente indica que los paquetes se generaron a partir del checkpoint original de distilbert/distilgpt2 el 2026-12-25. No se mencionan RLHF, DPO ni fine-tuning adicional en esta publicacion.

La aportacion tecnica del repositorio es la conversion y cuantizacion al formato `.xrt` en seis anchos de bits. Segun el autor, en precision completa el runtime elige el mismo token que la implementacion de referencia en 96 de 96 posiciones, lo que respalda la fidelidad del empaquetado en q16. En cuantizaciones mas bajas la calidad se degrada: 8 bits y superiores se mantienen mas cerca del original, mientras que 4 y 3 bits siguen generando frases coherentes pero se alejan del comportamiento del checkpoint.

## Capacidades

- Generacion de texto por continuacion (text-generation): completa frases a partir de un prefijo dado.
- No dispone de plantilla de chat ni de formatos de instruccion; funciona como modelo de autocompletado.
- Capacidad multilingue limitada segun la evidencia de la model card: las pruebas documentadas se limitan a continuacion en ingles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Ejecutable en el runtime XformAI en seis niveles de precision para ajustar memoria frente a fidelidad.

## Casos de uso

- Prototipado y pruebas de integracion del runtime XformAI: usar `distilgpt2-q16.xrt` como referencia de fidelidad (96/96 coincidencias) para validar que la infraestructura de ejecucion reproduce correctamente el modelo original.
- Autocompletado de texto en herramientas de escritura ligeras: completar frases o parrafos cortos en aplicaciones donde el presupuesto de memoria y computo es minimo.
- Generacion de texto en entornos educativos o demos: servir continuaciones en ingles en portatiles para explicar conceptos de modelos de lenguaje sin requerir infraestructura GPU.
- Comparacion de tecnicas de cuantizacion: disponer de q16, q8, q6, q5, q4 y q3 en un mismo formato permite medir empiricamente la degradacion de calidad al reducir bits.
- Generacion de datos sinteticos simples o relleno de texto: producir continuaciones en lote para tareas de baja criticidad donde la fidelidad exacta no es necesaria.
- Evaluacion de despliegue movil descartada: la model card aclara que no se ha probado en telefono, por lo que no deberia emplearse como argumento de viabilidad en movil sin validacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica documentada por el autor es la coincidencia de tokens frente a la implementacion de referencia a precision completa: 96 de 96 posiciones. No hay datos de MMLU, HumanEval, GSM8K ni de perplejidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al proceder de distilgpt2 (~82M parametros segun el modelo base), la huella es minima en todos los anchos de cuantizacion, pero el repositorio no publica cifras.
- GPU recomendadas: no disponible. Por el tamano del modelo base es esperable que funcione en GPUs consumer e incluso en CPU, aunque no se documenta.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base, pero sin verificacion en la model card.
- Opciones de despliegue: runtime XformAI con ficheros `.xrt`. No se ofrecen pesos en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: no disponibles. El autor indica que las pruebas se hicieron en un portatil y que el modelo no se ha ejecutado en telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| distilgpt2-xrt (este) | no disponible (base ~82M) | no disponible | 16/8/6/5/4/3 bits | Apache-2.0 | `.xrt` | Empaquetado para runtime XformAI; continuacion sin chat |
| distilbert/distilgpt2 (base) | ~82M (no confirmado en esta ficha) | 1024 segun documentacion habitual del modelo base, no verificada aqui | safetensors/PyTorch | Apache-2.0 | safetensors | Checkpoint original; compatible con transformers |
| GPT-2 small | ~124M | 1024 segun documentacion habitual, no verificada aqui | safetensors/PyTorch | MIT (segun publicacion original) | safetensors | Alternativa no destilada, mayor tamano |

Los datos de los modelos comparados no provienen de la informacion proporcionada en esta busqueda y se incluyen solo como referencia orientativa; se recomienda verificarlos antes de usarlos en produccion.

## Limitaciones y advertencias

- Es un modelo de continuacion sin formato de chat: no responde a instrucciones ni mantiene roles de conversacion.
- La evidencia de calidad se limita a continuaciones en ingles tras un prefijo concreto; el soporte multilingue no esta documentado.
- Las cuantizaciones de 4 y 3 bits pierden fidelidad frente al checkpoint original, segun reconoce el propio autor.
- Riesgo de alucinacion no evaluado: al ser un modelo pequeno de continuacion, no hay controles de veracidad documentados.
- Sesgos conocidos: no disponibles en la model card; al heredar de distilgpt2 son previsibles sesgos del corpus original, no cuantificados aqui.
- Dependencia del runtime XformAI: los ficheros `.xrt` no son compatibles con frameworks estandar sin conversion.
- El modelo no ha sido probado en telefono; no asumir viabilidad movil.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base heredado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/XformAI-india/distilgpt2-xrt
- Modelo base: https://huggingface.co/distilbert/distilgpt2
