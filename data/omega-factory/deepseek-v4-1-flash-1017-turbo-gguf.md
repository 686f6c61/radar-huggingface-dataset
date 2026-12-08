# Omega-Factory/DeepSeek-V4.1-Flash-1017-Turbo-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Turbo-GGUF es una distribucion cuantizada y podada del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017, publicada por Omega-Factory. Se trata de un modelo de arquitectura MoE (mixture of experts) con 40 capas y 384 expertos enrutados que se reducen a 320 con top-6, disenado para generacion de texto conversacional en ingles. El repositorio incluye tres variantes de cuantizacion (Q8_0, Q4_K_M y Q2_K) empaquetadas en formato GGUF para su uso con llama.cpp, llama-server y Ollama.

La relevancia de esta ficha radica en que Omega-Factory aplica una doble transformacion sobre el modelo base: primero poda expertos y despues cuantiza el resultado, documentando el proceso con verificacion SHA-256 y evaluaciones pareadas McNemar sobre ARC-MC, GSM8K y MATH-500. Esta trazabilidad es poco habitual en distribuciones GGUF de terceros y permite auditar la perdida de precision introducida por la compresion.

No obstante, existen discrepancias notables entre los metadatos del Hub y la model card: los parametros totales declarados en safetensors (657.884.565.104) no coinciden con los 439.308.048.336 indicados en la descripcion del repositorio, y el tamano del repo (1050 GB) contrasta con los 698,85 GB del modelo base BF16 y los 0,55 GB del artefacto Q4_K_M. Estas inconsistencias deben tenerse en cuenta antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) |
| Parametros totales | 657.884.565.104 (segun safetensors del Hub); 439.308.048.336 (segun model card); discrepancia no resuelta |
| Parametros activos | top-6 expertos de 320 enrutados (384 originales podados a 320) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q2_K |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/BF16 |
| Capas | 40 |
| Tamano del repo | 1050,0 GB |
| Tamano del artefacto Q4_K_M | 548.775.296 bytes (0,55 GB) |
| Tamano del modelo base BF16 | 698,85 GB |
| Hardware evaluado | 8x NVIDIA H200 |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 emplea una arquitectura transformer con mezcla de expertos (MoE): 40 capas, 384 expertos enrutados originalmente que Omega-Factory poda hasta 320, con activacion top-6 por token. Esta configuracion reduce el coste computacional por token frente a un modelo denso del mismo tamano, ya que solo se activa una fraccion de los parametros en cada paso. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO sobre el modelo base.

La innovacion principal de esta distribucion no reside en el entrenamiento sino en el pipeline de compresion: Omega-Factory aplica primero una poda de expertos y despues cuantiza el resultado a GGUF en tres precisiones. El proceso se documenta con hashes SHA-256 por artefacto, evaluaciones pareadas item a item (McNemar) y una matriz de precision que compara cada variante contra el baseline BF16. La model card advierte explicitamente que el campo `base_model_relation` del Hub solo admite los valores adapter, finetune, merge y quantized, por lo que se usa quantized como aproximacion aunque la derivacion real incluya poda.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Razonamiento aritmetico y matematico de varios pasos (evaluado en GSM8K y MATH-500).
- Razonamiento de sentido comun y conocimiento general (evaluado en ARC-MC).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con APIs de inferencia tipo OpenAI.
- Despliegue via llama.cpp, llama-server y Ollama.
- Soporte de Flash Attention (`-fa on`) y offload completo de capas a GPU (`-ngl 99`).
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo `language`.

## Casos de uso

- Evaluacion de modelos MoE a gran escala en laboratorio: el modelo permite reproducir benchmarks sobre ARC-MC, GSM8K y MATH-500 con la variante Q4_K_M en un unico host de 8x H200, gracias a la reduccion de huella frente al BF16.
- Prototipado de asistentes conversacionales en ingles: la ventana de 1.048.576 tokens permite mantener conversaciones con historial muy extenso o documentos largos en contexto sin truncamiento.
- Analisis de documentos extensos: con contexto de un millon de tokens se pueden procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada.
- Razonamiento matematico asistido: la variante Q4_K_M mantiene el rendimiento en GSM8K (96,50%) y MATH-500 (59,50%), adecuada para pipelines de resolucion de problemas aritmeticos donde la perdida de 0,50 pp es aceptable.
- Despliegue en entornos con restricciones de memoria: la variante Q2_K ocupa 0,55 GB en disco, lo que facilita pruebas en hardware limitado aunque con mayor degradacion en MATH-500 (-4,00 pp).
- Investigacion sobre cuantizacion y poda: el repositorio incluye evaluaciones pareadas McNemar con intervalos de confianza al 95%, util para estudiar el impacto de la compresion en modelos MoE.
- Integracion en pipelines llama.cpp/Ollama: los comandos de quickstart permiten levantar un servidor compatible con OpenAI en un solo paso (`llama-server -hf ... --port 8080`).

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion pareada sobre 200 items por tarea, decodificacion greedy con temperature 0.0 y seed 42):

| Variante | ARC-MC | GSM8K | MATH-500 | Estado |
|---|---:|---:|---:|---|
| Base-BF16 | 96,50% | 96,50% | 60,00% | Baseline |
| Q8_0 | 97,00% (+0,50 pp) | 96,50% (+0,00 pp) | 56,50% (-3,50 pp) | Casi sin perdida |
| Q4_K_M (recomendada) | 97,50% (+1,00 pp) | 96,50% (+0,00 pp) | 59,50% (-0,50 pp) | Recomendada |
| Q2_K | 97,50% (+1,00 pp) | 95,50% (-1,00 pp) | 56,00% (-4,00 pp) | Edge restringido |

Intervalos de confianza al 95% para Q4_K_M: ARC-MC [-0,96, 2,96], GSM8K [-1,96, 1,96], MATH-500 [-5,21, 4,21]. Todos cruzan cero, por lo que la diferencia con BF16 no es estadisticamente significativa a este tamano de muestra.

Conteo de flips McNemar para Q4_K_M: ARC-MC 1 roto / 3 arreglados (neto +1,00 pp); GSM8K 2 rotos / 2 arreglados (neto 0,00 pp); MATH-500 12 rotos / 11 arreglados (neto -0,50 pp). Para Q8_0 en MATH-500 se observan 16 rotos frente a 9 arreglados (neto -3,50 pp), la mayor degradacion entre variantes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. La model card advierte que el tamano en disco no equivale a VRAM y que el consumo real depende de arquitectura, backend, batch y longitud de contexto; recomienda perfilado de memoria pico.
- GPU recomendadas: el host evaluado es 8x NVIDIA H200. No se documentan otras configuraciones validadas.
- Cabe en GPU consumer: no confirmado. El modelo base BF16 ocupa 698,85 GB, por lo que la viabilidad en consumer depende de la variante cuantizada y del backend; la model card no aporta medidas de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`), llama-server (`--port 8080`), Ollama (`ollama run hf.co/...`). Compatible con endpoints.
- Parametros de sampling recomendados: temperature 0.0 y seed 42 para evaluacion determinista; temperature 0.6-0.7 con min_p 0.01 para chat interactivo; `-ngl 99 -fa on` para offload completo con Flash Attention.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La model card solo compara las variantes cuantizadas contra el propio modelo base BF16 de DeepSeek. Se indica "no disponible" para una comparativa con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Turbo (Q4_K_M) | 439.308.048.336 (model card) / 657.884.565.104 (safetensors) | 1.048.576 | MIT | GGUF | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (base BF16) | 439.308.048.336 (model card) | 1.048.576 | no disponible en esta ficha | safetensors | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub (657.884.565.104) y la model card (439.308.048.336) no coinciden; verificar antes de dimensionar infraestructura.
- Discrepancia de tamano: el repo declara 1050 GB, el base BF16 698,85 GB y el artefacto Q4_K_M 0,55 GB; la relacion entre estas cifras no esta explicada.
- Poda de expertos: el modelo no es una cuantizacion pura; se han eliminado 64 expertos enrutados (384 a 320), lo que puede alterar el comportamiento en dominios poco representados en la evaluacion.
- Evaluacion limitada: los benchmarks se basan en 200 items por tarea, con intervalos de confianza que cruzan cero; no constituyen prueba de equivalencia con BF16 prompt a prompt.
- MATH-500 es la tarea mas afectada: Q2_K pierde 4,00 pp y Q8_0 pierde 3,50 pp, con mas items rotos que arreglados.
- Idioma: solo ingles declarado; no hay soporte multilingue documentado.
- Capacidades no documentadas: no se confirma tool calling, function calling, agentes, vision ni modo thinking.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no se aportan tasas de alucinacion ni evaluaciones de fidelidad.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o seguridad.
- Licencia MIT: permite uso comercial, pero el modelo base puede tener condiciones propias no reflejadas en esta ficha; verificar la licencia de deepseek-ai/DeepSeek-V4.1-Flash-1017.
- Fecha de creacion futura (2026-12-08): metadato anomalo que conviene contrastar con la fuente original.
- Cero descargas y cero likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Omega-Factory/DeepSeek-V4.1-Flash-1017-Turbo-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Pagina de release y benchmarks: https://omega-factory.ai/models/deepseek-v4-1-flash-1017-turbo-gguf-v1
- Licencia MIT: https://opensource.org/license/mit
- Repositorio llama.cpp (referenciado por la libreria gguf): no disponible en la informacion proporcionada
- Ollama (referenciado en quickstart): no disponible en la informacion proporcionada
