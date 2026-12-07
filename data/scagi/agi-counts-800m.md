# ScAGI/agi-counts-800m

## Resumen

AGI Counts 800M es un modelo de lenguaje experimental desarrollado por ScAGI que no emplea una arquitectura Transformer, sino un predictor de siguiente token basado en recuentos (counts) condicionado por hasta ocho tokens de contexto aprendidos. El checkpoint contiene 800 millones de posiciones de entrenamiento y 800 millones de entradas contextuales retenidas, a las que se suman recuentos de unigramas. Su objetivo declarado es explorar una via alternativa a las redes neuronales profundas para la modelizacion del lenguaje, orientada a ejecucion en CPU.

El modelo no es un chatbot ni sigue instrucciones: la model card lo describe explicitamente como un predictor de tokens, no como un modelo conversacional. Se distribuye en un formato propietario little-endian denominado CNTFLAT1, con 17.482.338.216 bytes en crudo y 4.236.866.289 bytes comprimidos con Zstandard. Su relevancia es principalmente de investigacion: permite reproducir el entrenamiento completo (cuatro hilos, 41 minutos y 54 segundos) a partir de datos publicos fijados por commit.

En la comparacion interna con el modelo de 400M sobre las mismas 224 respuestas de test, el 800M obtiene 5,885 bits/token frente a 5,846 del 400M, es decir, un resultado ligeramente peor en test aunque mejor en dev (5,876 frente a 5,884). El propio autor advierte que la comparacion cambia simultaneamente la mezcla de datos y la escala, y que las salidas del 800M aun presentan deriva en ejemplos como Physicalism.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor de siguiente token basado en recuentos con hasta 8 tokens de contexto aprendidos; no es un Transformer |
| Parametros totales | no disponible (el nombre 800M se refiere a posiciones de entrenamiento y entradas contextuales, no a parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 8 tokens de contexto aprendidos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | CNTFLAT1 little-endian; 17.482.338.216 bytes en crudo, 4.236.866.289 bytes comprimidos con Zstandard |

## Arquitectura y entrenamiento

La arquitectura se aparta del paradigma Transformer: el modelo predice el siguiente token a partir de tablas de recuentos condicionados por un maximo de ocho tokens de contexto que se aprenden durante el entrenamiento. El checkpoint retiene 800 millones de entradas contextuales y 800 millones de posiciones de entrenamiento, mas recuentos de unigramas adicionales. El formato CNTFLAT1 es little-endian y se verifica mediante checksum del checkpoint en crudo recogido en manifest.json, con un script `src/verify` incluido en el repositorio.

Los datos de entrenamiento son exactamente 400 millones de posiciones de SmolTalk (commit fijado 5feaf2fd3ffca7c237fc38d1861bc30365d48ffa) y 400 millones adicionales de FineWeb-Edu (commit fijado 87f09149ef4734204d70ed1d046ddc9ca3f2b8f9). FineWeb-Edu se distribuye bajo ODC-By 1.0 y estan sujetos tambien los terminos de Common Crawl; deben consultarse los terminos de origen de SmolTalk. El autor senala que la deduplicacion exacta normalizada no garantiza una descontaminacion semantica. El entrenamiento con cuatro hilos tardo 41 minutos y 54 segundos, excluyendo preparacion, archivado y puntuacion. No se documenta RLHF, DPO ni ninguna fase de ajuste por preferencias.

## Capacidades

- Prediccion de siguiente token mediante recuentos contextuales de hasta ocho tokens.
- Generacion de texto a partir de una palabra o secuencia inicial (por ejemplo, `predict.py model-800m.cntflat Physicalism --tokens 64`).
- Puntuacion de secuencias (scoring) mediante `src/score.py` con el modo `plain`.
- Verificacion de integridad del checkpoint mediante `src/verify` y hashes en manifest.json.
- Reproducibilidad completa del entrenamiento a partir de datos publicos fijados por commit.
- Ejecucion en CPU, sin requerir GPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo Instruct ni sigue instrucciones; no hay modo thinking, vision ni audio.
- La funcion de memoria de prompt de 2K que aparece en la demo no forma parte de este checkpoint.

## Casos de uso

- Investigacion sobre modelos de lenguaje sin Transformer: el modelo sirve como linea base reproducible para estudiar prediccion por recuentos frente a arquitecturas neuronales, gracias a que el entrenamiento completo se reconstruye en menos de una hora con cuatro hilos.
- Experimentos de modelizacion estadistica del lenguaje: util para comparar bits/token de recuentos condicionados con n-gramas clasicos y con modelos neuronales pequenos sobre el mismo corpus de evaluacion.
- Docencia y divulgacion: permite ilustrar en un entorno controlado y de bajo coste como se mide la perplejidad y que significa condicionar sobre contexto, sin necesidad de GPU.
- Analisis de mezclas de datos: al entrenar con proporciones conocidas de SmolTalk y FineWeb-Edu, se puede usar para estudiar el efecto de la composicion del corpus en las metricas de dev y test.
- Evaluacion de deriva generativa: util para estudiar fenomenos de drift en la generacion de texto en modelos con contexto muy corto (el autor cita el ejemplo de Physicalism).
- Reproduccion y auditoria de pipelines: los scripts de descarga, verificacion, preparacion y puntuacion permiten auditar un flujo completo de entrenamiento y evaluacion con hashes y commits fijados.
- Pruebas de infraestructura en CPU: sirve para validar pipelines de descarga, descompresion Zstandard y verificacion de checksums en maquinas sin acelerador.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas internas de bits/token sobre 224 respuestas de test y sobre dev, comparando con el modelo de 400M del mismo autor:

| Metrica | AGI Counts 800M | AGI Counts 400M |
|---|---|---|
| Bits/token en test (224 respuestas) | 5,885 | 5,846 |
| Bits/token en dev | 5,876 | 5,884 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que esta comparacion modifica tanto la mezcla de datos como la escala, por lo que no aisla el efecto del tamano.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse sin GPU; el entrenamiento de referencia usa cuatro hilos.
- Espacio en disco: aproximadamente 22 GB para los archivos comprimido y en crudo (4,2 GB comprimidos y 17,5 GB en crudo).
- Memoria RAM: no disponible de forma explicita; debe preverse capacidad suficiente para cargar el checkpoint en crudo de 17,5 GB o implementar carga parcial.
- GPU recomendadas: no aplica; no se documenta soporte GPU.
- Cabe en GPU consumer: no disponible; el formato CNTFLAT1 no es compatible con runners estandar.
- Opciones de despliegue: scripts propios del repositorio (`download.py`, `src/verify`, `predict.py`, `src/score.py`), compilacion con `make` y descompresion con `zstd`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; solo se documenta el tiempo de entrenamiento (41m 54s con cuatro hilos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AGI Counts 800M | no disponible (800M posiciones de entrenamiento) | 8 tokens | Recuentos condicionados, CPU | no disponible | Hugging Face (ScAGI/agi-counts-800m) |
| AGI Counts 400M | no disponible (400M posiciones de entrenamiento) | no disponible | Recuentos condicionados, CPU | no disponible | Referenciado en la model card (`base400`) |
| Transformers pequenos tipo SmolLM | cientos de millones | miles de tokens | Transformer decoder | variable | Hugging Face |

La comparacion con modelos Transformer de tamano similar no esta disponible en la informacion proporcionada; el unico comparable documentado es el AGI Counts 400M del mismo autor.

## Limitaciones y advertencias

- No es un Transformer ni un chatbot: no sigue instrucciones y no debe emplearse en tareas conversacionales o de agente.
- Contexto efectivo de solo ocho tokens, lo que limita drasticamente la coherencia en generaciones largas.
- Deriva en las salidas: el autor reconoce que los resultados del 800M aun presentan drift en ejemplos como Physicalism.
- En test rinde peor que el modelo de 400M (5,885 frente a 5,846 bits/token), aunque mejor en dev; la comparacion confunde escala y mezcla de datos.
- La deduplicacion exacta normalizada no garantiza descontaminacion semantica; los textos de entrenamiento y evaluacion publicos no se incluyen en el repositorio.
- Licencia no disponible: no se puede confirmar el uso comercial. FineWeb-Edu esta bajo ODC-By 1.0 con terminos de Common Crawl, y deben consultarse los terminos de SmolTalk.
- Idiomas soportados no documentados.
- Formato propietario CNTFLAT1 sin soporte en herramientas estandar de inferencia.
- Requiere unos 22 GB de disco y no se documentan requisitos de RAM.
- Riesgo de alucinacion y de salidas incoherentes inherente a un modelo de recuentos con contexto minimo.
- La memoria de prompt de 2K mostrada en la demo no esta incluida en este checkpoint.
- Modelo con cero descargas y cero likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScAGI/agi-counts-800m
- Dataset SmolTalk (commit fijado): https://huggingface.co/datasets/HuggingFaceTB/smoltalk/tree/5feaf2fd3ffca7c237fc38d1861bc30365d48ffa
- Dataset FineWeb-Edu (commit fijado): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9
