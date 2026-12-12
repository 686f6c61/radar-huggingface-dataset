# ulanvamos/kumru-2b-tr-autocomplete-gguf

## Resumen

Kumru-2B Turkish Autocomplete (GGUF) es un ajuste fino del modelo base `vngrs/Kumru-2B-Base`, un transformer de 2.375 millones de parametros con tokenizador BPE turco personalizado de 50.000 tokens. Lo desarrolla el usuario `ulanvamos` y esta orientado a una tarea muy concreta: autocompletado de siguiente palabra y multi-palabra en turco con baja latencia, pensado para integrarse a nivel de sistema en entradas de chat, correo formal y texto tecnico con mezcla turco-ingles.

El modelo se distribuye unicamente en formato GGUF para `llama.cpp`, con dos cuantizaciones (Q8_0 y Q5_K_M), y esta publicado bajo licencia Apache-2.0. Su interes practico esta en que resuelve un nicho poco cubierto: prediccion de texto en turco lista para produccion en hardware de consumo, con un peso de tan solo 1,6-2,4 GB.

No se trata de un modelo conversacional generalista, sino de un especialista de autocompletado. La model card reporta una reduccion de perplejidad de validacion de 46486,30 a 23,18 tras dos epocas de entrenamiento LoRA, lo que indica que el ajuste transforma por completo el comportamiento del modelo base hacia la tarea objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Kumru-2B), tokenizador BPE turco de 50K |
| Parametros totales | 2.375.138.304 (2,37B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 1024` |
| Tipos de cuantizacion | Q8_0 (~2,4 GB) y Q5_K_M (~1,6 GB) |
| Idiomas soportados | Turco (tr) e ingles (en), con mezcla de codigo TR+EN |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido con `llama-bpe`) |

## Arquitectura y entrenamiento

El modelo parte de `vngrs/Kumru-2B-Base`, un transformer decoder-only de 2,37B parametros con tokenizador BPE turco propio de 50.000 tokens. Sobre esa base se aplico un ajuste fino con LoRA en BF16 de rango 32 y alpha 64 sobre todas las proyecciones lineales, con 33,9 millones de parametros entrenables. Los adaptadores se fusionaron de vuelta a BF16 y el resultado se convirtio a GGUF con el pre-tokenizador `llama-bpe`.

El dataset de entrenamiento consta de 116.228 frases de entrenamiento y 2.372 de validacion, compuestas por Tatoeba turco (CC-BY 2.0), Leipzig Turkish News 2024 y Wikipedia 2021 (CC-BY 4.0), mas ejemplos curados de chat turco, correo formal y mezcla tecnica TR+EN. El entrenamiento se ejecuto durante dos epocas en una NVIDIA L4, y la perplejidad de validacion paso de 46486,30 (loss 10,7469) a 23,18 (loss 3,1434). No se menciona uso de RLHF ni DPO.

## Capacidades

- Prediccion de siguiente palabra y multi-palabra en turco, optimizada para autocompletado de baja latencia.
- Autocompletado en contextos de chat informal, correo formal y texto general en turco.
- Manejo de mezcla de codigo turco-ingles en entradas tecnicas y de programacion.
- Compatible con endpoints de `llama.cpp` (`llama-server`), lo que permite integrarlo como servicio HTTP local.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad conversacional limitada: el ajuste esta orientado a continuacion de texto, no a dialogo multi-turno generalista.

## Casos de uso

- Autocompletado a nivel de sistema en escritorio: integrar el modelo detras de un servicio local `llama-server` y consultarlo en cada pulsacion de tecla para sugerir la siguiente palabra en cualquier aplicacion de texto en turco, aprovechando su tamano reducido y baja latencia.
- Redaccion de correo formal en turco: sugerir continuaciones de frase en clientes de correo, ya que el dataset incluye ejemplos curados de correo formal turco.
- Asistente de chat en turco: ofrecer sugerencias de respuesta o continuacion en aplicaciones de mensajeria, con la ventaja de que el modelo cabe en GPU de consumo.
- Soporte a programadores turcos: autocompletar comentarios y texto tecnico con mezcla TR+EN, gracias a los ejemplos de code-switching del dataset.
- Prototipado de teclados predictivos moviles o de accesibilidad: el modelo Q5_K_M de 1,6 GB puede ejecutarse en entornos con recursos limitados mediante `llama.cpp`.
- Filtrado y normalizacion de texto turco en pipelines de datos: usar el modelo como predictor de continuidad para detectar frases truncadas o mal formadas en corpus turcos.
- Experimentacion academica en modelado de lenguaje turco: base ligera y de licencia permisiva para estudiar tecnicas de ajuste fino y cuantizacion en un idioma de recursos medios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado es la perplejidad de validacion:

| Metrica | Antes del ajuste | Despues del ajuste (2 epocas) |
|---|---|---|
| Perplejidad de validacion | 46486,30 | 23,18 |
| Loss de validacion | 10,7469 | 3,1434 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,4 GB para Q8_0 y 1,6 GB para Q5_K_M, mas overhead de contexto (el ejemplo usa `-c 1024`).
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM o mas; el entrenamiento se realizo en una NVIDIA L4, lo que sugiere que la inferencia es holgada en ese perfil.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 2060) para Q8_0; Q5_K_M cabe en perfiles de 4 GB.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` (documentado en la model card); compatible con otros frontends de `llama.cpp` como Ollama o `llama-cpp-python`, aunque no se documentan explicitamente.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que esta optimizado para baja latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada para establecer una comparativa rigurosa. Como referencia estructural, el modelo se apoya en `vngrs/Kumru-2B-Base` (misma familia, 2,37B parametros, Apache-2.0), pero no se han publicado metricas comparativas frente a otras alternativas de autocompletado turco.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Kumru-2B TR Autocomplete | 2,37B | no disponible | Apache-2.0 | GGUF |
| Kumru-2B-Base | 2,37B | no disponible | Apache-2.0 | safetensors (base) |
| Alternativas de autocompletado turco | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en autocompletado: no esta disenado para dialogo general, razonamiento complejo ni generacion larga; su uso fuera de la tarea puede degradar la calidad.
- Riesgo de alucinacion y continuaciones incoherentes en contextos alejados de los datos de entrenamiento (chat, correo, noticias, Wikipedia).
- Cobertura limitada a turco e ingles; no se documenta soporte para otras lenguas.
- Longitud de contexto no especificada en la model card; el ejemplo de despliegue limita a 1024 tokens, lo que restringe el contexto disponible en produccion.
- Dataset de entrenamiento relativamente pequeno (116.228 frases), lo que puede limitar la generalizacion a dominios muy especificos.
- Solo se distribuyen dos cuantizaciones GGUF; no hay pesos en safetensors del modelo ajustado en el repositorio.
- Aunque la licencia es Apache-2.0, conviene verificar las licencias de los datasets de origen (Tatoeba CC-BY 2.0, Leipzig CC-BY 4.0) si se redistribuye el modelo en productos comerciales.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ulanvamos/kumru-2b-tr-autocomplete-gguf
- Modelo base: https://huggingface.co/vngrs/Kumru-2B-Base
- Tatoeba (dataset, CC-BY 2.0): https://tatoeba.org
- Leipzig Corpora Collection (dataset, CC-BY 4.0): https://wortschatz.uni-leipzig.de/en/download
- `llama.cpp` (runtime): https://github.com/ggml-org/llama.cpp
