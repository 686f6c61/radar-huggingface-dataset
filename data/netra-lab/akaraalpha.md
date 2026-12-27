# Netra-Lab/AkaraAlpha

## Resumen
AkaraAlpha es un modelo seq2seq de transliteracion de jemer romanizado a escritura jemer (por ejemplo, `brodae` a ប្រដែ), desarrollado por Netra-Lab. Con solo 78.705 parametros, esta disenado para convertir palabras escritas en alfabeto latino a caracteres jemer, un problema concreto para usuarios que teclean jemer mediante teclados latinos o sistemas de romanizacion informal.

El modelo combina un encoder BiGRU con atencion aditiva y un decoder GRU, implementado en Keras, y se acompana de una comprobacion contra un diccionario de 38.743 palabras jemer mediante busqueda por haz y correccion de Levenshtein. Su relevancia radica en que supera a baselines mas grandes (incluido un Transformer con el triple de parametros) con un coste computacional minimo, lo que lo hace viable en entornos muy limitados.

La ficha se basa en la model card publicada y en los resultados declarados por el autor (no verificados externamente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq encoder-decoder: BiGRU + GRU con atencion aditiva |
| Parametros totales | 78.705 (encoder 46.784, decoder 31.921) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada limitada a palabras de hasta 25 caracteres latinos; salida hasta 24 caracteres jemer) |
| Tipos de cuantizacion | No disponible (modelo de tamano reducido; no se documentan esquemas de cuantizacion) |
| Idiomas soportados | Jemer (km); entrada romanizada en alfabeto latino (26 letras) |
| Licencia | MIT |
| Formato de pesos | Keras (libreria `keras`; el repositorio no detalla extensiones adicionales) |

## Arquitectura y entrenamiento
El modelo es un encoder-decoder a nivel de caracter con embeddings de 32 dimensiones (separados para entrada y salida). El encoder es una BiGRU de 64 unidades por direccion seguida de una proyeccion a 64 dimensiones que genera las claves y valores para la atencion. El decoder es una GRU de 64 unidades inicializada con ceros (no recibe el estado final del encoder; toda la informacion de la entrada llega via atencion aditiva de Keras con escala aprendida) y una capa softmax sobre 81 identificadores de salida. La salida se genera de forma autoregresiva hasta el marcador de fin.

La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset; los resultados se declaran sobre 5.714 palabras reservadas de un dataset de transliteracion de texto jemer (20% hold-out). El sistema completo integra busqueda por haz (recomendado k = 5), normalizacion con `khmerspell` y una comprobacion contra un diccionario de 38.743 palabras jemer, con sustitucion por la palabra del diccionario mas cercana en distancia de Levenshtein (hasta dos ediciones). El proyecto esta publicado bajo licencia MIT, con codigo en GitHub y el paquete `netra-transliterate` en PyPI.

## Capacidades
- Transliteracion de palabras jemer romanizadas a escritura jemer a nivel de caracter.
- Busqueda por haz con k configurable (3, 5, 7, 10) para generar multiples candidatos.
- Comprobacion contra diccionario de 38.743 palabras jemer y correccion ortografica por distancia de Levenshtein.
- Normalizacion previa con el paquete `khmerspell`.
- Interfaz de escritura en navegador mediante `netra-transliterate --serve`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Uso a nivel de palabra; no se indica soporte de frases largas o texto multilingue fuera del jemer romanizado.

## Casos de uso
- Teclado de escritura jemer para usuarios que escriben con teclado latino: la interfaz `--serve` y el paquete permiten convertir palabras romanizadas a jemer en tiempo real, con sugerencias ordenadas por diccionario.
- Normalizacion de datos en corpus jemer romanizados: transliterar titulares o entradas de formularios escritos en alfabeto latino para unificarlos con texto en escritura jemer.
- Correccion de romanizaciones informales: la comprobacion de diccionario y el limite de dos ediciones corrigen palabras mal romanizadas y proponen la forma jemer valida.
- Autocompletado y busqueda en aplicaciones: generar hasta 10 candidatos por palabra (k = 10) para ofrecer sugerencias en buscadores o cajas de texto con bajo coste (167 ms por palabra).
- Sistemas de bajo consumo y despliegue en dispositivo: con 78.705 parametros y 21,92 ms por palabra en modo greedy, es adecuado para entornos sin GPU o con recursos limitados.
- Procesamiento de formularios y registros historicamente romanizados: convertir campos de texto jemer romanizado a jemer estandar en pipelines de ingestion, usando modo greedy o haz segun la precision requerida.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados). Character error rate (CER) de los modelos solos sobre las 5.714 palabras reservadas:

| Modelo | Parametros | CER (%) |
|---|---:|---:|
| AkaraAlpha | 78.705 | 15,07 |
| Transformer | 248.337 | 17,78 |
| Attention BiLSTM | 96.753 | 18,26 |
| LSTM | 58.417 | 31,78 |
| GRU | 46.385 | 51,64 |
| RNN | 42.609 | 102,41 |

Rendimiento del sistema completo con comprobacion de diccionario (precision de palabra y latencia):

| Decodificacion | Top-1 | Top-K | Latencia por palabra |
|---|---:|---:|---:|
| Greedy | 44,44% | 44,44% | 21,92 ms |
| Beam k = 3 | 70,06% | 78,72% | 66,03 ms |
| Beam k = 5 (recomendado) | 73,60% | 83,41% | 94,15 ms |
| Beam k = 7 | 74,87% | 85,60% | 122,10 ms |
| Beam k = 10 | 75,85% | 87,37% | 167,21 ms |

## Requisitos de hardware
- VRAM estimada: minimo; con 78.705 parametros (del orden de decenas de miles de parametros en coma flotante de 32 bits) el modelo ocupa menos de 1 MB en memoria, por lo que no requiere GPU.
- GPU recomendadas: ninguna especifica; puede ejecutarse en CPU de forma interactiva (94 ms por palabra con haz k = 5).
- Compatibilidad con GPU consumer: si, con cualquier GPU actual, aunque el cuello de botella es la latencia por palabra, no la VRAM.
- Opciones de despliegue: paquete `netra-transliterate` (PyPI), `netra-transliterate --serve` para interfaz web, y ejecucion en Keras/TensorFlow. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 21,92 ms por palabra en greedy y 94,15 ms con haz k = 5 segun el autor; throughput no publicado.

## Comparativa con modelos similares
No se dispone de comparativa con otros modelos publicados del mismo tipo en la informacion proporcionada. La model card incluye una comparativa interna contra baselines entrenados sobre el mismo dataset:

| Modelo | Parametros | CER (%) | Disponibilidad |
|---|---:|---:|---|
| AkaraAlpha | 78.705 | 15,07 | Repo en Hugging Face y paquete PyPI |
| Transformer (baseline) | 248.337 | 17,78 | No disponible |
| Attention BiLSTM (baseline) | 96.753 | 18,26 | No disponible |
| LSTM (baseline) | 58.417 | 31,78 | No disponible |
| GRU (baseline) | 46.385 | 51,64 | No disponible |
| RNN (baseline) | 42.609 | 102,41 | No disponible |

## Limitaciones y advertencias
- Ambito restringido a palabras de hasta 25 caracteres romanizados y salida de hasta 24 caracteres jemer; no esta documentado el comportamiento en frases o texto continuo.
- La mayor parte de la precision depende de la comprobacion contra el diccionario: la precision top-1 sube de 44,44% (modelo solo) a 73,60% con haz k = 5 y diccionario.
- Riesgo de error en palabras fuera del diccionario o con romanizacion ambigua; el CER del modelo solo es 15,07%.
- Los resultados no estan verificados externamente (`verified: false` en el model-index).
- Sesgos linguisticos o regionales en la romanizacion no documentados en la model card.
- Licencia MIT; no se especifican restricciones adicionales para uso comercial.
- La latencia depende de la modalidad de decodificacion y de la disponibilidad del diccionario de 38.743 palabras.
- No se documenta cifra de descargas relevante (69 descargas, 0 likes en el momento de la consulta) ni soporte comunitario amplio.

## Enlaces
- Hugging Face: https://huggingface.co/Netra-Lab/AkaraAlpha
- GitHub: https://github.com/netra-ai-lab/Romanized-Khmer-to-Khmer-Transliteration
- Paquete PyPI: https://pypi.org/project/netra-transliterate/
- Paquete `khmerspell`: https://pypi.org/project/khmerspell/
