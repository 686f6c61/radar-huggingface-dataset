# SZLHOLDINGS/MiniEmbed-Nano

## Resumen

MiniEmbed-Nano es un artefacto publicado por SZL Holdings en Hugging Face que consiste en una tabla NumPy determinista de 64 filas por 12 dimensiones, destinada a inspeccionar vectores de tokens construidos mediante hash y un pooling simple. No se trata de un modelo de embeddings neuronales entrenado, sino de un fixture de software y referencia: los identificadores de token se derivan con SHA-256, se reducen modulo 64 y se proyectan sobre una tabla L2-normalizada. El autor lo etiqueta explicitamente como "software / reference / test fixture" y advierte que no debe confundirse con el artefacto MiniEmbed de 3290 × 128 basado en SVD, alojado en otro repositorio.

El repositorio contiene unicamente un archivo NumPy (`mini_embed.npz`, 6.892 bytes segun la model card) con los arrays `table` (64 × 12, float64), `V` (int64) y `D` (int64). No se incluye `config.json`, ni un loader empaquetado en el Hub, ni codigo de inferencia: la implementacion de carga y forward-pass reside en el paquete canonico `szl_khipu` del repositorio GitHub del autor. La model card indica que no se ha establecido ninguna puntuacion de retrieval o analogia para este artefacto.

Su relevancia es limitada y acotada al ambito de la verificacion de software: sirve como fixture reproducible para probar pipelines de carga de arrays, comprobar esquemas y validar receipts de entrenamiento sintetico. No es un modelo de lenguaje, no genera texto, no soporta tool calling ni razonamiento, y no dispone de benchmarks de calidad. Cualquier evaluacion como modelo de IA seria un error de categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de embeddings hash+tabla (no neuronal); SHA-256 del token id modulo 64, mean-pool y normalizacion L2 |
| Parametros totales | 768 valores en la tabla (64 × 12); no es un modelo con parametros entrenados |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia) |
| Tipos de cuantizacion | no disponible; los pesos se publican como float64 en NumPy |
| Idiomas soportados | no disponible (no hay tokenizador linguistico; el hash opera sobre cadenas) |
| Licencia | Apache-2.0 |
| Formato de pesos | NumPy `.npz` (`mini_embed.npz`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La "arquitectura" es una tabla estatica de 64 vectores de 12 dimensiones. Para obtener el vector de un token, el paquete canonico calcula el SHA-256 del identificador de token, toma el resultado modulo 64 como indice de fila, recupera el vector correspondiente y, para secuencias, aplica mean-pooling seguido de normalizacion L2. El resultado es determinista dado un seed; la model card cita el seed `20260721` para la construccion del fixture. No hay descenso de gradiente, ni word2vec, ni transformer, ni ningun proceso de entrenamiento neuronal: la tabla se construye de forma determinista y se guarda.

No se documenta un corpus de entrenamiento, un numero de tokens, ni fases de RLHF o DPO, porque no existen en este artefacto. El receipt de entrenamiento (`TRAINING_RECEIPT.json`) reporta un SHA-256 del archivo de pesos (`ae31a3a7...e6e3b`) y etiqueta los resultados como "REPORTED"; la propia model card aclara que la revision de la tarjeta no descargo, rehasheo ni inspecciono el archivo, y que un digest sin firmar no autentica autoria ni medicion. Tampoco se reportan metricas de energia (marcadas como UNAVAILABLE) ni soporte CUDA (UNAVAILABLE; la ejecucion es NumPy en CPU).

## Capacidades

- Generacion de vectores de embedding deterministas para cadenas de texto mediante hash y lookup en tabla.
- Mean-pooling de secuencias de vectores y normalizacion L2 de la salida.
- Reproducibilidad exacta dado un seed fijo, util para tests de regresion.
- Inspeccion de esquemas de arrays NumPy (formas, tipos de datos, valores finitos).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en sentido linguistico.
- No dispone de modo thinking, vision ni audio.
- No es un modelo de lenguaje: no genera texto.

## Casos de uso

- Fixture de tests unitarios: usar la tabla como dato de referencia para verificar que un loader de arrays NumPy lee correctamente formas `[64, 12]`, `[]` y tipos `float64`/`int64`, y que rechaza pickles con `allow_pickle=False`.
- Validacion de pipelines de ingesta de artefactos: comprobar que un sistema de CI descarga, verifica el hash reportado y registra la revision exacta antes de comparar resultados entre ejecuciones.
- Prueba de reproducibilidad determinista: ejecutar `mini_embed.build(seed=20260721)` y comparar la salida con el archivo publicado para detectar regresiones en el codigo de construccion del paquete `szl_khipu`.
- Demostracion didactica de embeddings por hash: ilustrar en un cuaderno como un esquema hash+tabla produce vectores normalizados sin entrenamiento, y contrastarlo con embeddings neuronales reales.
- Verificacion de receipts y procedencia: integrar el artefacto en un flujo que compruebe la coherencia entre el receipt de entrenamiento y el archivo de pesos, como ejemplo de trazabilidad de artefactos de software.
- Prueba de humo de entornos NumPy: validar instalaciones de NumPy y versiones de Python en contenedores, cargando el `.npz` y comprobando que los arrays son finitos y con las formas esperadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que no hay puntuacion de analogia, ni de retrieval, ni reclamacion de varianza SVD para este artefacto (esa reclamacion pertenece a la tabla de 3290 × 128, un artefacto distinto).

## Requisitos de hardware

- VRAM: no aplica; la ejecucion es NumPy en CPU y el archivo pesa 6.892 bytes.
- GPU recomendadas: ninguna; CUDA figura como UNAVAILABLE en la model card.
- Cabe en cualquier consumer GPU y en cualquier CPU, pero no se aprovecha de GPU.
- Opciones de despliegue: carga directa con `numpy.load(..., allow_pickle=False)` y el paquete `szl_khipu`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se reportan mediciones.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la informacion proporcionada; el artefacto no es un modelo de embeddings neuronales y no admite comparacion por parametros, contexto o rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias

- No es un modelo neuronal ni un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval o GSM8K.
- No se ha establecido ninguna metrica de calidad (analogia, retrieval); usarlo como embedding en produccion carece de base empirica.
- El receipt y el SHA-256 son reportados por el autor y no han sido rehasheados ni verificados de forma independiente segun la propia model card.
- No se incluye loader ni `config.json` en el Hub; la implementacion vive en un repositorio externo, lo que introduce dependencia de codigo no empaquetado.
- La model card advierte de que no debe confundirse con el MiniEmbed de 3290 × 128 (SVD) alojado en `SZLHOLDINGS/szl-kernels`.
- La unicidad de Lambda permanece como conjetura abierta (Conjecture 1 OPEN) segun el autor.
- No hay garantia de endpoint alojado, revision servida ni despliegue; la ruta `POST /api/infer` citada es contexto ilustrativo de una demo.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero su valor practico comercial es practicamente nulo al ser un fixture.
- No se reportan sesgos porque no hay datos de entrenamiento linguistico; el riesgo de alucinacion no aplica al no generar texto.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/MiniEmbed-Nano
- Snapshot inmutable revisado: https://huggingface.co/SZLHOLDINGS/MiniEmbed-Nano/blob/01e82f36ff722528233f76daf899c18f8cb5aaa2/README.md
- Fuente canonica (GitHub): https://github.com/szl-holdings/szl-khipu
- README de la fuente del publicador: https://github.com/szl-holdings/szl-khipu/blob/e53e3d24b22e356eb986c373aee27b3b3e7947ec/hf/MiniEmbed-Nano/README.md
- Evidencia revisada: https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/MiniEmbed-Nano/README.md
- Demo Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Tarjeta hermana: https://huggingface.co/SZLHOLDINGS/szl-khipu
- Artefacto MiniEmbed 3290 × 128 (distinto): https://huggingface.co/SZLHOLDINGS/szl-kernels
- ORCID del autor: https://orcid.org/0009-0001-0110-4173
