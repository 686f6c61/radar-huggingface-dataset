# nitpicky-app/nitpicky-grammar-open

## Resumen

Nitpicky grammar, open set es una coleccion de modelos de correccion gramatical del ingles desarrollada por nitpicky-app, publicada bajo licencia CC BY-SA 4.0 para permitir uso comercial. El repositorio, de 4,1 GB, agrupa cinco artefactos: dos etiquetadores ONNX de 32 bits (`standard/` y `thorough/`), un etiquetador ONNX de 8 bits (`light/`, 346 MB), un modelo verificador en safetensors (`checker/`) que descarta correcciones dudosas y un adaptador LoRA (`12b-adapter/`) para el modelo base `google/gemma-4-12B`.

Los etiquetadores siguen el paradigma GECToR: asignan una etiqueta a cada palabra y aplican las ediciones de forma iterativa. Los checkpoints de partida declarados son `microsoft/deberta-base`, `microsoft/deberta-large`, `distilroberta-base` y `google/gemma-4-12B`. La propuesta resulta relevante porque el conjunto por defecto de la aplicacion Nitpicky (modelos Standard, Light, Thorough y 12B) solo es gratuito para uso no comercial; esta variante abierta ofrece una alternativa con licencia permisiva para productos comerciales, asumiendo una perdida medible de recall.

No se proporciona informacion sobre parametros totales, longitud de contexto ni cuantizaciones mas alla del 8-bit ONNX de `light/`. El modelo trabaja en ingles y procesa una frase cada vez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Etiquetadores tipo GECToR sobre checkpoints DeBERTa / DistilRoBERTa; adaptador LoRA sobre `google/gemma-4-12B` |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una frase por peticion) |
| Tipos de cuantizacion | ONNX 8-bit (`light/`), ONNX 32-bit (`standard/`, `thorough/`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (etiquetadores) y safetensors (checker y adaptador LoRA) |

Detalle de artefactos del repositorio:

| Carpeta | Contenido |
|---|---|
| `light/` | ONNX 8-bit, 346 MB |
| `standard/` | ONNX 32-bit, sin detector de huecos de la app |
| `thorough/` | Etiquetador grande ONNX 32-bit, se ejecuta junto a `standard/` |
| `checker/` | Modelo pequeno en safetensors que rechaza correcciones dudosas; no se integra en la app |
| `12b-adapter/` | Adaptador LoRA para `google/gemma-4-12B` |

## Arquitectura y entrenamiento

Los etiquetadores funcionan como GECToR: para cada token se predice una etiqueta de edicion y se aplican varias pasadas hasta estabilizar la correccion. `light/` emplea pesos ONNX cuantizados a 8 bits, mientras que `standard/` y `thorough/` usan precision de 32 bits. El `checker/` actua como filtro de segundo nivel que descarta candidatos de baja confianza antes de devolver la correccion. El adaptador LoRA de 12B se invoca con un prompt fijo: "Fix grammatical errors in this sentence: <sentence>" seguido de "Corrected:", con decodificacion greedy y parada en el primer salto de linea.

Los datos de entrenamiento combinan ediciones y texto de C4_200M (CC BY 4.0) y C4 (ODC-BY), Stack Exchange (CC BY-SA), Wikipedia via WikEd (CC BY-SA), REALEC (CC BY-SA 4.0), ELLIPSE y PERSUADE 2.0 (CC BY 4.0), ErAConD, Wikinews (CC BY 2.5), Tatoeba (CC BY 2.0 FR) y Project Gutenberg, ademas de errores generados por scripts propios. Parte de las respuestas correctas fueron generadas por el propio modelo 12B aqui publicado y parte de las del 12B por `gpt-oss-20b` (Apache 2.0). El autor declara que todos los checkpoints de partida y profesores implicados tienen licencias permisivas (DeBERTa bajo MIT, DistilRoBERTa y Gemma 4 12B bajo Apache 2.0). No se documenta uso de RLHF ni DPO.

## Capacidades

- Correccion gramatical y ortotipografica de frases en ingles mediante etiquetado por token al estilo GECToR.
- Deteccion de errores de articulos, preposiciones, tiempo verbal y comas, especialmente en textos de estudiantes.
- Filtrado de correcciones dudosas con el modelo `checker/`, que reduce falsos positivos a costa de recall.
- Operacion sobre frases individuales, con soporte multiversion (Light, Standard, Thorough o 12B con LoRA) segun el equilibrio entre tamano y calidad.
- Ejecucion en aplicacion de escritorio mediante el motor `nitpicky-engine-cli` del proyecto open source.
- No se documentan capacidades de tool calling, agentes, vision, audio ni generacion de texto libre general.

## Casos de uso

- Correccion de textos en productos comerciales: al tener licencia CC BY-SA 4.0 sin restricciones no comerciales, la variante `standard/` con `checker/` puede integrarse en editores, correctores de formularios o plataformas de redaccion que se distribuyan bajo licencia compatible.
- Revision de articulos y notas en ingles en un pipeline editorial: aplicar `thorough/` junto a `standard/` sobre cada frase y mostrar al redactor las sugerencias, dado que en textos de escritores nativos el modelo se aproxima mucho al modelo por defecto de la aplicacion.
- Integracion en extensiones de navegador o IDE: `light/` (ONNX 8-bit, 346 MB) permite inferencia local sin GPU dedicada, con una puntuacion de 49,0 % en el conjunto de Wikipedia frente al 50,2 % del modelo por defecto.
- Preprocesado de datasets de entrenamiento para otros modelos: usar los etiquetadores para limpiar texto de corpus de C4 o Wikipedia antes de tareas de clasificacion o generacion.
- Correccion de mensajes de chat o soporte al cliente en ingles: cada frase se procesa de forma aislada, por lo que encaja en flujos donde se revisa una frase por turno.
- Evaluacion comparativa de sistemas GEC: la ficha de puntuaciones sobre BEA-2019 y Wikipedia permite usarlo como linea base abierta en estudios academicos.
- Correccion de nivel avanzado con 12B: aplicar el adaptador LoRA sobre Gemma 4 12B cuando se dispone de una GPU capaz de alojar el modelo completo y se necesita la mayor puntuacion (71,4 F0.5 en BEA-2019).

## Benchmarks y rendimiento

Puntuaciones proporcionadas por el autor. La columna "Modelo por defecto" es el mismo sistema con el modelo por defecto de la app (licencia solo no comercial). Metrica F0.5, mayor es mejor.

| Modelo | BEA-2019 test (P, R) | Modelo por defecto |
|---|---|---|
| Light | No medido | 71,4 |
| Standard, con checker | 64,5 (78,6 / 37,6) | 72,3 |
| Thorough, con checker | 67,4 (79,2 / 42,2) | 73,9 |
| 12B | 71,4 (80,6 / 49,0) | 77,5 |

Evaluacion sobre 300 frases de ediciones recientes de Wikipedia (180 con correccion de un editor, 120 correctas):

| Modelo | Puntuacion | Correccion del editor aplicada | Frases correctas modificadas | Puntuacion del modelo por defecto |
|---|---|---|---|---|
| Light | 49,0 % | 41,7 % | 1,7 % | 50,2 % |
| Standard, con checker | 48,5 % | 45,6 % | 4,2 % | 50,2 % |
| Thorough, con checker | 49,0 % | 46,7 % | 3,3 % | 49,6 % |

Las puntuaciones de BEA-2019 provienen de Codabench (subida del 2026-12-19); los modelos por defecto comparados son versiones del 2026-12-15. El autor indica que hoy los modelos por defecto puntuan 71,2 (Light), 72,1 (Standard), 73,9 (Thorough) y 76,8 (12B). La diferencia frente a BEA-2019 se concentra en el recall: los modelos abiertos pasan por alto mas errores, sobre todo de articulos, preposiciones, tiempo verbal y comas.

## Requisitos de hardware

- `light/`: ONNX 8-bit de 346 MB; cabe con holgura en CPU y en cualquier GPU consumer.
- `standard/`: ONNX 32-bit; el tamano exacto no esta publicado. Se ejecuta en CPU, aunque con mayor latencia que `light/`.
- `thorough/`: etiquetador grande ONNX 32-bit; se ejecuta junto a `standard/`. Su huella exacta no esta publicada.
- `checker/`: modelo pequeno en safetensors, probablemente DeBERTa-base o DistilRoBERTa; inferencia en CPU viable.
- `12b-adapter/`: el adaptador LoRA es ligero, pero el modelo base Gemma 4 12B requiere VRAM para 12 000 millones de parametros; no se documenta cuantizacion recomendada ni requisitos minimos.
- Opciones de despliegue: motor Rust propio (`nitpicky-engine-cli`), ONNX Runtime para los etiquetadores y cargadores compatibles con LoRA sobre Gemma 4 12B. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEA-2019 F0.5 | Licencia | Uso comercial |
|---|---|---|---|---|---|
| Granite grammar open set (este) | No disponible | Una frase | 64,5-71,4 segun variante | CC BY-SA 4.0 | Si, bajo licencia compatible |
| Nitpicky Standard/Light/Thorough (app) | No disponible | Una frase | 71,4-73,9 | Solo no comercial | No |
| Nitpicky 12B (app) | 12 000 M (Gemma 4 12B) | Una frase | 77,5 | Solo no comercial | No |
| GECToR original (Omelianchuk et al.) | ~120-340 M segun variante | Una frase | No disponible en esta ficha | MIT (codigo) | Depende de los datos |

No se dispone de datos de otros sistemas GEC comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles.
- Procesa una frase cada vez; no mantiene contexto entre frases ni parrafos.
- En textos de estudiantes se espera que pase por alto mas de la mitad de los errores.
- El recall es notablemente inferior al de los modelos por defecto de la app (por ejemplo, 37,6 % frente a los modelos solo no comerciales en BEA-2019), lo que puede no ser aceptable en correccion automatica de alta exigencia.
- El `checker/` no esta integrado en la aplicacion de escritorio; su uso requiere llamarlo directamente.
- La licencia CC BY-SA 4.0 obliga a distribuir derivados bajo la misma licencia, lo que puede no ser compatible con productos cerrados.
- Los datos de entrenamiento incluyen C4 (texto web) cuyos autores retienen derechos sobre el contenido; se recomienda revisar `DATA_LICENSES.md`.
- Parte de las etiquetas de entrenamiento fueron generadas por modelos (gpt-oss-20b y el propio 12B), con el riesgo de sesgo y alucinacion propio de datos sinteticos.
- No hay datos publicados sobre sesgos por genero, raza o variedad dialectal.
- El adaptador 12B debe usarse con decodificacion greedy y parada en el primer salto de linea para reproducir los resultados declarados.

## Enlaces

- Hugging Face: https://huggingface.co/nitpicky-app/nitpicky-grammar-open
- Coleccion de modelos de gramatica: https://huggingface.co/collections/nitpicky-app/grammar-6b328164e5429899f96817d5
- Repositorio de la aplicacion Nitpicky: https://github.com/nitpicky-app/nitpicky
- Licencias de datos: https://github.com/nitpicky-app/nitpicky/blob/main/docs/DATA_LICENSES.md
- Modelos no comerciales de referencia: https://huggingface.co/nitpicky-app/grammar-standard, https://huggingface.co/nitpicky-app/grammar-light, https://huggingface.co/nitpicky-app/grammar-thorough, https://huggingface.co/nitpicky-app/grammar-12b
- C4_200M: https://github.com/google-research-datasets/C4_200M-synthetic-dataset-for-grammatical-error-correction
