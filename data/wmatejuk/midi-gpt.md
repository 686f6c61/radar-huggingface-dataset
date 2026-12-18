# wmatejuk/midi-gpt

## Resumen

`midi-gpt` es una coleccion de checkpoints de modelos de lenguaje GPT-2 entrenados sobre MIDI, publicada por el usuario de Hugging Face `wmatejuk` (Wojciech Mat, autor del repositorio `midi-codecs`). No es un modelo unico, sino un conjunto de ejecuciones de barrido de leyes de escala (IsoFLOP scaling laws) en las que cada subcarpeta corresponde a una combinacion `(presupuesto de computo, tamano de modelo)`, por ejemplo `C1e17-d256-6.45M`, que indica un presupuesto de 1e17 FLOPs, una anchura de 256 y aproximadamente 6,45 millones de parametros.

El modelo resuelve el problema de la generacion simbolica de musica: tokeniza eventos MIDI (notas, tiempos, pedal de sostenido) mediante un codec propio y aprende a continuar secuencias de tokens que despues se reconstruyen como ficheros `.mid`. Su relevancia es metodologica: sirve como banco de pruebas reproducible para estudiar como escala la perdida de validacion en funcion del computo y del tamano en un dominio discreto y de vocabulario reducido, con la infraestructura de preprocesado publicada en abierto.

La arquitectura es GPT-2 (transformer causal decoder-only) con tokenizador y codec MIDI acoplados. El repositorio ocupa 18,4 GB y contiene multiples subcarpetas de checkpoints; la longitud de contexto, los parametros exactos de cada variante y la licencia no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only tipo GPT-2 |
| Parametros totales | Variable por subcarpeta; el ejemplo `C1e17-d256-6.45M` tiene 6,45 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No aplica / no disponible (dominio MIDI, no texto natural) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Cada checkpoint es un GPT-2 de tamano fijo definido por el sufijo de la subcarpeta (`{budget}-{width}-{params}`), entrenado con un presupuesto de computo IsoFLOP concreto. El entrenamiento se realiza sobre secuencias de tokens MIDI producidas por el codec `midi-codecs`, que incluye un preprocesador (`FortepyanPreprocessor`) con el mismo tratamiento de pedal de sostenido (CC64) que los conjuntos de entrenamiento y un codec diadico por defecto que exige alturas de piano en el rango 21-108.

Junto a los pesos, cada subcarpeta incluye `midi_codec.json`, que documenta como se tokenizaron las notas, y `summary.json`, con los valores de N (parametros), D (tokens), FLOPs y perdida de validacion de esa ejecucion. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset de MIDI ni si se aplico RLHF, DPO o ajuste por instrucciones; el pipeline declarado es `text-generation` sobre tokens MIDI, sin alineamiento conversacional.

## Capacidades

- Generacion autorregresiva de secuencias de tokens MIDI a partir de un prompt codificado con `midi-codecs`.
- Continuacion de piezas musicales existentes: el ejemplo de la model card carga un `.mid`, lo codifica y genera hasta 256 tokens nuevos.
- Reconstruccion de la salida a fichero MIDI mediante `codec.untokenize(..., complete_notes=True)` y `notes_to_midi`.
- Manejo coherente del pedal de sostenido (CC64) gracias al preprocesador Fortepyan.
- Compatibilidad con el ecosistema `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y con endpoints compatibles segun los tags del repositorio.
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades multilingues de texto natural.

## Casos de uso

- Investigacion de leyes de escala: comparar la perdida de validacion registrada en `summary.json` entre subcarpetas para ajustar curvas IsoFLOP en un dominio simbolico, algo mas barato que repetir el barrido en texto natural.
- Generacion de acompanamientos para piano: dado un fragmento `.mid` en el rango 21-108, continuar la pieza con `max_new_tokens` configurable y escuchar el resultado tras `notes_to_midi`.
- Prototipado de modelos musicales: usar los checkpoints pequenos (6,45 M de parametros) como linea base rapida antes de entrenar variantes mayores con el mismo codec.
- Aumento de datos musicales: generar variaciones de un corpus MIDI existente para ampliar un dataset de entrenamiento de modelos de transcripcion o de analisis armonico.
- Educacion y demos interactivas: construir un cuaderno que cargue un checkpoint y muestre el efecto del presupuesto de computo en la calidad de la continuacion generada.
- Validacion de pipelines de tokenizacion MIDI: comprobar que un preprocesador propio reproduce el tratamiento de CC64 del codec antes de integrarlo en un sistema mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la perdida de validacion por ejecucion, almacenada en el `summary.json` de cada subcarpeta junto con N, D y FLOPs; no se proporcionan valores numericos concretos en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. El checkpoint de ejemplo (6,45 M de parametros) cabe holgadamente en cualquier GPU consumer, incluso en CPU; el repositorio completo de 18,4 GB requiere espacio en disco equivalente si se descarga entero.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos unos pocos GB de VRAM es suficiente para las variantes pequenas.
- Cabe en GPU consumer: si, para los checkpoints de menor tamano; las variantes mayores del barrido no estan cuantificadas en la informacion disponible.
- Opciones de despliegue: `transformers` (metodo documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| midi-gpt (`C1e17-d256-6.45M`) | 6,45 M | No disponible | MIDI simbolico | No disponible | Hugging Face |
| MusicTransformer (referencia academica) | No disponible | No disponible | MIDI simbolico | No disponible | Implementaciones de terceros |
| MuseNet (OpenAI, no publico) | No disponible | No disponible | MIDI simbolico | No disponible | No disponible como pesos |
| GPT-2 base (referencia de arquitectura) | 124 M | 1024 tokens | Texto natural | MIT (segun publicacion original) | Hugging Face |

La comparativa es aproximada: `midi-gpt` se distingue por estar orientado a un barrido de leyes de escala con codec propio y por publicar `summary.json` por ejecucion, mientras que las alternativas musicales citadas no ofrecen ese desglose de computo y perdida.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Dominio restringido: el codec diadico por defecto exige alturas de piano en 21-108; entradas fuera de ese rango pueden fallar o degradarse.
- No es un modelo de texto: los tags incluyen `text-generation`, pero la salida son tokens MIDI, no lenguaje natural.
- Riesgo de alucinacion musical: como modelo autorregresivo, puede generar notas incoherentes o fuera de compas; no hay filtro de validacion musical documentado.
- Longitud de contexto no documentada, lo que impide planificar piezas largas con garantias.
- El repositorio agrupa multiples checkpoints en subcarpetas; es necesario indicar `subfolder` al cargar y descargar solo la variante deseada para evitar los 18,4 GB completos.
- No se documentan sesgos del dataset de entrenamiento ni la procedencia de los MIDI utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wmatejuk/midi-gpt
- Repositorio del codec MIDI: https://github.com/WojciechMat/midi-codecs
