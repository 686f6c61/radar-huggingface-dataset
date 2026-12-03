# Omega-Factory/Gemma-4-31B-Turbo-GGUF

## Resumen

Gemma-4-31B-Turbo-GGUF es una build comprimida y cuantizada del modelo denso multimodal google/gemma-4-31b, publicada por Omega-Factory. No se trata de un modelo nuevo ni de un fine-tune: el autor aplica una poda estructural de las capas feed-forward del transformer denso base y despues cuantiza el resultado en formato GGUF para su uso con llama.cpp. El resultado pasa de 31,27B a 28,30B parametros (se eliminan unos 2,97B de parametros MLP) y de 61,41 GB en BF16 a 21,33 GB en Q4_K_M, una reduccion del 65,3% en disco.

La relevancia de esta ficha esta en que el autor publica de forma explicita la matriz de coste en calidad: cada nivel de cuantizacion (Q8_0, Q4_K_M, Q2_K) viene acompanado de su delta medido en ARC-MC, GSM8K y MATH-500 respecto al base, con intervalos de confianza al 95% y analisis de flips a nivel de item (McNemar). Es un ejercicio de transparencia poco habitual en el ecosistema GGUF y permite decidir con datos si merece la pena asumir la perdida de precision.

El modelo conserva la torre de vision en BF16 sin tocar (fichero mmproj separado) y declara hasta 256K de contexto nativo, aunque las evaluaciones publicadas se hicieron a 16K. La licencia es Apache 2.0, heredada del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso + encoder de vision (Gemma 4 31B), con poda estructural de capas FFN |
| Parametros totales | 28,30B (comprimido desde 31,27B; -2,97B en parametros MLP). Dato real en safetensors del repo: 27.724.632.636 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K nativo; evaluado a 16K |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q2_K; vision projector en BF16 |
| Idiomas soportados | No disponible (campo `language` vacio en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero mmproj BF16 separado para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4 con encoder de vision acoplado. Omega-Factory no reentrena: aplica una poda estructural sobre las capas feed-forward, reduciendo el ancho intermedio del MLP de 21.504 a 18.432 (72 x 256, alineado a QK_K para compatibilidad con los kernels de cuantizacion de llama.cpp). Esa reduccion elimina 2,97B parametros y deja el total en 28,30B. Posteriormente cuantiza los pesos a GGUF en los niveles Q8_0, Q4_K_M y Q2_K. La torre de vision se mantiene intacta en BF16 y se distribuye como fichero mmproj aparte.

No hay informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni procesos de RLHF/DPO: son datos heredados del base google/gemma-4-31b y no se detallan en la model card. La revision base declarada es `5bbc2fb1c1b2c611d06e3d9f23c170ba21659d89`. El autor advierte explicitamente de que el campo `base_model_relation` del Hub solo admite adapter, finetune, merge o quantized, y que ninguno significa "pruned", por lo que se usa `quantized` como valor mas cercano y la derivacion completa se documenta en el README.

## Capacidades

- Generacion de texto y razonamiento en modo denso, heredadas del base Gemma 4 31B.
- Razonamiento matematico: GSM8K al 83% y MATH-500 al 34% en la build Q4_K_M.
- Vision multimodal: la torre de vision se conserva en BF16 y se carga via mmproj con `llama-mtmd-cli`.
- Inferencia local con llama.cpp: compatible con `llama-cli`, `llama-server` y Ollama.
- Contexto largo: hasta 256K nativo declarado (evaluado a 16K).
- Sin chat template incluido: el autor indica usar doble salto de linea o token de fin de secuencia como stop sequences.
- Tool calling / function calling: no documentado en la informacion disponible.
- Modo thinking: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas (campo de idiomas vacio).

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: la build Q4_K_M ocupa 21,33 GB en disco, lo que permite cargarla en una RTX 3090 o 4090 con margen ajustado para KV cache a contextos moderados. Es el escenario principal para el que se publica esta build.
- Razonamiento matematico asistido en entornos sin conectividad: con GSM8K al 83% y MATH-500 al 34%, sirve para resolver problemas de aritmetica y algebra de nivel escolar y preuniversitario en local, sin depender de APIs.
- Procesamiento de documentos con imagen: al conservar la torre de vision en BF16, se puede usar `llama-mtmd-cli` para extraer y razonar sobre texto en capturas, formularios o diagramas, combinando OCR implicito con generacion.
- Analisis de contexto largo en local: los 256K de contexto nativo permiten cargar transcripciones extensas, expedientes o bases de codigo en una sola pasada, aunque conviene validar el rendimiento real a esas longitudes porque las evaluaciones publicadas solo llegan a 16K.
- Prototipado de pipelines de IA sin coste de API: con licencia Apache 2.0 y formato GGUF, es adecuado para entornos de desarrollo donde se quiere iterar sobre prompts y flujos de agente sin facturacion por token.
- Educacion e investigacion reproducible: la matriz de cuantizacion publicada (con SHA-256 por variante y analisis McNemar) permite usar el modelo como caso de estudio de como afecta la compresion al rendimiento en tareas concretas.
- Sustitucion de modelos mayores en hardware restringido: cuando el base BF16 de 61,41 GB no cabe pero se necesita capacidad multimodal, la build Q2_K (16,98 GB) ofrece una opcion de compromiso con perdidas documentadas de 4,5-5,5 pp.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos sobre 200 items por tarea:

| Variante | Tamano disco | ARC-MC | GSM8K | MATH-500 |
|---|---:|---:|---:|---:|
| Base-BF16 | 61,41 GB | 97,00% | 86,00% | 37,00% |
| Q8_0 | 29,48 GB | 95,00% (-2,00 pp) | 85,00% (-1,00 pp) | 37,00% (+0,00 pp) |
| Q4_K_M (recomendada) | 21,33 GB | 93,50% (-3,50 pp) | 83,00% (-3,00 pp) | 34,00% (-3,00 pp) |
| Q2_K | 16,98 GB | 92,50% (-4,50 pp) | 80,50% (-5,50 pp) | 31,50% (-5,50 pp) |

Intervalos de confianza al 95% para Q4_K_M: ARC-MC [-6,40, -0,60] pp (diferencia significativa); GSM8K [-8,35, +2,35] pp (no concluyente); MATH-500 [-8,87, +2,87] pp (no concluyente). El autor senala que solo ARC-MC muestra una perdida estadisticamente resoluble; en GSM8K y MATH-500 la caida queda dentro del error de medida.

Analisis de flips (McNemar) para Q4_K_M: ARC-MC 8 rotos / 1 arreglado sobre 200; GSM8K 18 rotos / 12 arreglados; MATH-500 21 rotos / 15 arreglados. Los SHA-256 de cada artefacto estan publicados en la model card.

## Requisitos de hardware

- VRAM estimada: el autor no la publica ("Not measured", "Not qualified"). Como referencia, Q4_K_M son 21,33 GB en disco; a eso hay que sumar KV cache y overhead del runtime, por lo que en la practica se necesita mas de 21,33 GB de VRAM para contexto no trivial.
- GPU recomendadas: no calificadas por el autor. Por tamano, encajan A100 40/80 GB, H100, L40S y RTX 6000 Ada. En consumer, RTX 3090/4090 (24 GB) es el limite ajustado para Q4_K_M; Q2_K (16,98 GB) es mas holgado en 24 GB.
- Cabe en consumer GPU: si, en gamas de 24 GB con Q4_K_M o Q2_K, y en 16 GB solo con Q2_K y contexto corto. El autor no lo garantiza.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/Omega-Factory/Gemma-4-31B-Turbo-GGUF`) y `llama-mtmd-cli` con mmproj para vision. vLLM y TGI no estan documentados para esta build GGUF.
- Latencia y throughput: no disponibles. El autor recomienda hacer perfilado de memoria pico en el despliegue real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Gemma-4-31B-Turbo Q4_K_M (esta build) | 28,30B (podado) | 256K | GGUF | Apache 2.0 | Vision BF16 intacta; deltas de calidad publicados |
| google/gemma-4-31b (base) | 31,27B | 256K | safetensors / BF16 | Apache 2.0 | Referencia de calidad; 61,41 GB en BF16 |
| Gemma-4-31B-Turbo Q2_K | 28,30B (podado) | 256K | GGUF | Apache 2.0 | 16,98 GB; perdidas de 4,5-5,5 pp |
| Otras builds GGUF del base | 31,27B | 256K | GGUF | Apache 2.0 | Cuantizacion sin poda; no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros ni de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La compresion no anade capacidades: el autor lo declara explicitamente ("this is compression, not improvement").
- Perdida de calidad medible: -3,50 pp en ARC-MC para Q4_K_M con intervalo de confianza que excluye el cero; -4,50 pp en Q2_K. En GSM8K y MATH-500 la caida no es estadisticamente concluyente pero existe en la media.
- No hay garantia de recuperar capacidad perdida por la poda; el autor lo indica en la seccion "Not included".
- Sin chat template: hay que gestionar manualmente las stop sequences (doble salto de linea o token de fin de secuencia), lo que complica la integracion en pipelines conversacionales.
- Idiomas no declarados: el campo `language` esta vacio, asi que no hay garantia documentada de cobertura multilingue.
- VRAM y memoria real no medidas ni calificadas por el autor; el tamano en disco no equivale al consumo en runtime.
- Sin datos publicados de tool calling, modo thinking ni capacidades de agente.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluacion especifica de factualidad en la informacion disponible.
- Sesgos: no documentados en la model card; se heredan del base Gemma 4 31B.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-31b en su propia model card.
- Repositorio con solo 234 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy limitado, sin reportes independientes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Omega-Factory/Gemma-4-31B-Turbo-GGUF
- Pagina de release de Omega Factory: https://omega-factory.ai/models/gemma-4-31b-turbo-gguf-v1
- Modelo base: https://huggingface.co/google/gemma-4-31b
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
