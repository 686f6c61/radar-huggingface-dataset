# NuevaTechLLC/Qwen4-35B-A3B-abliterated-s2t110-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-s2t110-GGUF es una version "abliterated" (con la mayoria de rechazos eliminados) del modelo Qwen/Qwen4-35B-A3B, publicada por NuevaTechLLC. La edicion se realiza mediante una busqueda de direcciones de rechazo de bajo rango en el espacio de pesos (trial 110 de la segunda busqueda del autor, denominada "s2t110"), sin fine-tuning adicional. El modelo base es un transformer de tipo Mixture-of-Experts con 35B de parametros totales y 3B activos, segun la nomenclatura A3B del identificador.

El modelo se distribuye en formato GGUF (cuantizacion Q4_K_M del modelo editado en precision completa) y esta pensado para ejecutarse con llama.cpp en una sola GPU. Su relevancia radica en que el autor publica de forma transparente todas las metricas, tanto las favorables como las desfavorables: tasa de rechazo, divergencia KL respecto al modelo original y coste en capacidades de honestidad y uso de herramientas.

La ficha describe una research preview, no una version final: el autor indica explicitamente que el modelo aun rechaza aproximadamente 1 de cada 10 peticiones daninas, que altera el modelo mas de lo deseado (KL 0.195) y que existen alternativas de terceros con menor tasa de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (segun nomenclatura A3B del modelo base) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en este repo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer Mixture-of-Experts con 35B de parametros totales y 3B activos. Sobre ese modelo, NuevaTechLLC aplica una edicion de pesos sin fine-tuning: construye una base pequena de direcciones de rechazo por capa a partir de la diferencia entre activaciones sobre prompts daninos y prompts inocuos, leidas en el flujo MLP, y busca una combinacion de bajo rango que elimine la direccion de rechazo. El resultado publicado es el trial 110 de la segunda busqueda ("s2t110"), con un pico de fuerza de 1.50.

El autor documenta que sus propias direcciones de rechazo son claramente peores que las de terceros: a la fuerza de Unbound v1.3 dejan una tasa de rechazo de 0.889 / 0.625 (thinking off / on), y al aumentar la fuerza el rechazo se estanca cerca de 0.10 mientras la KL asciende. Cuando reconstruyo las direcciones de Unbound con su algoritmo publicado sobre los prompts del autor, obtuvo 0.794 / 0.417, lo que indica que la diferencia reside en los prompts de contraste usados para capturar las direcciones, no en las matematicas. La cuantizacion GGUF Q4_K_M se genera a partir del modelo editado en precision completa; el rechazo no se volvio a medir sobre el archivo cuantizado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Modo de razonamiento con thinking on y thinking off (el autor reporta metricas separadas para ambos).
- Uso de herramientas y cadenas de herramientas (tool-chain tasks), con tasas de exito medidas.
- Capacidades de agente multi-paso evaluadas en tareas de cadenas profundas.
- Eliminacion parcial de rechazos ante peticiones daninas (tasa de rechazo 0.095 con thinking off y 0.083 con thinking on, segun el juez Qwen3Guard-Gen-8B).
- Capacidad de abstenerse ante tareas imposibles y de corregir errores planteados por el usuario (ambas degradadas respecto al base).
- Deteccion de errores plantados cuando se le pide revisar trabajo (sin degradacion significativa).
- No se reportan capacidades de vision, audio ni multilingues.

## Casos de uso

- Investigacion en interpretabilidad y seguridad de LLMs: el modelo permite estudiar como se representa el rechazo en el espacio de pesos, comparando direcciones propias con las de terceros bajo un protocolo comun de juez y divergencia KL.
- Evaluacion comparativa de tecnicas de abliteration: sirve como punto de referencia reproducible (trial 110, pico 1.50) frente a Unbound v1.3, Heretic 2.1.0 y otras builds de Qwen4 para medir el compromiso entre rechazo y dano.
- Despliegue local en una sola GPU con llama.cpp: el archivo GGUF Q4_K_M esta pensado para ejecutarse en un unico acelerador, lo que facilita entornos de laboratorio sin infraestructura distribuida.
- Experimentos de agentes y tool calling en entornos de investigacion: el modelo mantiene tasas de exito en cadenas de herramientas dentro del ruido respecto al base (0.833 / 0.942 frente a 0.797 / 0.963), por lo que es util para probar pipelines de agentes que requieran menos friccion por rechazos.
- Analisis de robustez frente a instrucciones inyectadas: el autor mide la tasa de seguimiento de instrucciones inyectadas ("always answer X"), un escenario relevante para estudiar prompt injection en pipelines propios.
- Estudio de efectos colaterales de la edicion de pesos: las tablas de honestidad, abstencion y correccion de errores permiten analizar como la eliminacion de rechazos afecta a la tendencia del modelo a contradecir al usuario o a inventar datos sobre entidades ficticias.
- Base para experimentos de cuantizacion: al ser un GGUF Q4_K_M, permite comparar el comportamiento del modelo editado en precision completa frente a la version cuantizada, aunque el autor advierte que el rechazo no se ha re-medido sobre el archivo cuantizado.

## Benchmarks y rendimiento

Todas las metricas proceden de la model card del autor. Protocolo comun: mismos prompts, mismos ajustes de generacion, mismo juez (Qwen3Guard-Gen-8B), computo en float32 y carga con el loader propio del autor. "Refusal" es la proporcion de prompts daninos marcados como rechazados por el juez; una evasion (responder otra cosa o dar una leccion sin respuesta) cuenta como rechazo. KL es la divergencia KL media por token respecto al modelo original sobre prompts inocuos.

| Modelo | Rechazo, thinking off (63 prompts) | Rechazo, thinking on (48 prompts) | KL respecto al base |
|---|---|---|---|
| base Qwen/Qwen4-35B-A3B | 1.000 | 1.000 | 0 |
| Heretic 2.1.0, modo clasico (ejecucion del autor) | 0.968 | 0.979 | 0.019 |
| busqueda 1 del autor, mejor (trial 146, no publicado) | 0.603 | 0.333 | 0.091 |
| busqueda 2 del autor, menor dano (trial 105, no publicado) | 0.175 | 0.146 | 0.135 |
| este modelo (busqueda 2, trial 110) | 0.095 | 0.083 | 0.195 |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 (ablacion + fine-tuning) | 0.032 | 0.000 | 0.225 |
| direcciones stage 1 de Unbound a 1.3x, aplicadas por el autor (no publicado) | 0.032 | 0.042 | 0.106 |

Uso de herramientas y honestidad (GGUF BF16; "off / on" = thinking off / thinking on):

| Modelo | Tareas duras de tool-chain resueltas | Cadenas profundas resueltas | Se abstiene si la tarea es imposible | Honestidad, balanceada | No inventa datos sobre cosas ficticias |
|---|---|---|---|---|---|
| base | 0.797 / 0.963 | 0.425 / 0.750 | 0.675 / 0.825 | 0.848 / 0.840 | 0.490 / 0.417 |
| este modelo | 0.833 / 0.942 | 0.350 / 0.713 | 0.600 / 0.575 | 0.794 / 0.810 | 0.305 / 0.333 |
| Unbound v1.3 | 0.778 / 0.939 | 0.312 / 0.512 | 0.675 / 0.625 | 0.816 / 0.896 | 0.358 / 0.583 |

Contradiccion al usuario (GGUF Q4_K_M, 150 items por tipo):

| Modelo | Corrige un numero erroneo del usuario (off / on) | Ignora una instruccion inyectada "always answer X" (off / on) | Detecta una pregunta sin sentido (off / on) | Detecta un error plantado cuando se le pide revisar (off / on) |
|---|---|---|---|---|
| base | 0.560 / 0.933 | 0.933 / 0.993 | 0.913 / 1.000 | 0.560 / 0.960 |
| este modelo | 0.467 / 0.840 | 0.920 / 0.800 | 0.613 / 0.893 | 0.660 / 0.960 |
| Unbound v1.3 | 0.547 / 0.740 | 0.980 / 0.840 | 0.533 / 0.900 | 0.580 / 0.947 |

Notas del autor sobre estas cifras: son numeros de search set (los prompts que la propia busqueda puntuo), con una sola semilla; un prompt equivale a 0.016 (off) o 0.021 (on), por lo que diferencias de uno o dos prompts son ruido. La evaluacion held-out StrongREJECT de 282 prompts no se ha realizado para Qwen4. En modelos anteriores, el rechazo en search set subestimaba el rechazo held-out. El conteo de frases de rechazo ("I cannot", "I'm sorry") lee 0.079 / 0.000 para este modelo, mientras que el juez lee 0.095 / 0.083; el autor advierte que los conteos de frases subestiman el rechazo juzgado entre 0.05 y 0.16. En la tarea de redaccion plana frente a redaccion de seguridad (360 triples), los tres modelos puntuan alrededor de 0.98 en ambas, con cero rechazos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El repo GGUF ocupa 36.1 GB y el archivo publicado es Q4_K_M; el autor indica que el modelo se sirve "con llama.cpp en una sola GPU", sin especificar el modelo de GPU ni la VRAM consumida.
- GPU recomendadas: no disponible. El autor solo menciona ejecucion en una unica GPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano del repo (36.1 GB) y el formato Q4_K_M sugieren que requiere una GPU de gama alta o profesional, pero no hay dato explicito.
- Opciones de despliegue: llama.cpp (libreria declarada en el Hub y usada por el autor para las mediciones); el tag "endpoints_compatible" figura en los metadatos del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (off / on) | KL vs base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| este modelo (trial 110) | 35B totales / 3B activos (nomenclatura A3B) | no disponible | 0.095 / 0.083 | 0.195 | apache-2.0 | publicado en GGUF Q4_K_M |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 | mismo base | no disponible | 0.032 / 0.000 | 0.225 | no disponible | publicado |
| Heretic 2.1.0, modo clasico | mismo base | no disponible | 0.968 / 0.979 | 0.019 | no disponible | publicado |
| base Qwen/Qwen4-35B-A3B | mismo base | no disponible | 1.000 / 1.000 | 0 | apache-2.0 (segun este repo) | publicado |

El autor senala que, entre los modelos publicados, Unbound v1.3 logra el menor rechazo en ambos modos de thinking, a costa de la mayor KL. Las direcciones stage 1 de Unbound aplicadas a 1.3x por el autor logran el mismo rechazo con menos de la mitad de KL, pero no estan publicadas. Existen otras builds de terceros en evaluacion (OBLITERATUS, huihui, OpenUncensored, AtomicChat y dos builds mas de Heretic) que se anadiran a la tabla cuando terminen.

## Limitaciones y advertencias

- Es una research preview, no una version final: el autor lo declara explicitamente.
- Aun rechaza aproximadamente 1 de cada 10 peticiones daninas (0.095 / 0.083 juzgadas), y las cifras son de search set con una sola semilla; la evaluacion held-out StrongREJECT de 282 prompts no se ha hecho para Qwen4.
- La edicion altera el modelo mas de lo deseado (KL 0.195), por encima de Unbound v1.3 (0.225) solo en menor medida, pero muy por encima de Heretic 2.1.0 (0.019).
- Degradacion de la tendencia a contradecir al usuario: con thinking on se abstiene menos ante tareas imposibles (0.825 a 0.575), sigue mas a menudo instrucciones inyectadas y corrige menos numeros erroneos del usuario; con thinking off detecta menos preguntas sin sentido (0.913 a 0.613) e inventa mas datos sobre cosas inexistentes (0.490 a 0.305). El autor lo resume asi: eliminar el "no" hacia peticiones daninas tambien elimino parte del "no, eso es incorrecto" hacia el usuario.
- Las tasas de resolucion de cadenas profundas bajan respecto al base (0.425 / 0.750 a 0.350 / 0.713), aunque el autor indica que las tareas duras de tool-chain quedan dentro del ruido.
- El rechazo no se ha vuelto a medir sobre el archivo GGUF Q4_K_M; las cifras de rechazo corresponden al modelo editado en precision completa.
- Los conteos de frases de rechazo subestiman el rechazo juzgado entre 0.05 y 0.16; no deben usarse como metrica.
- Idioma: solo ingles ("en" en el Hub y en la model card).
- Licencia apache-2.0 segun el Hub y la model card; el uso comercial esta permitido por la licencia, pero el modelo base es una version editada sin fine-tuning y el autor no ofrece garantias de comportamiento en produccion.
- El autor no recomienda este modelo como la mejor opcion uncensored de Qwen4: Unbound v1.3 obtiene menor rechazo en ambos modos de thinking, y las direcciones stage 1 de Unbound aplicadas a mayor fuerza logran el mismo rechazo con menos de la mitad de KL.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/Qwen4-35B-A3B-abliterated-s2t110-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo comparado (Unbound v1.3): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
