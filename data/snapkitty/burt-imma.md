# Snapkitty/burt-imma

## Resumen

BURT-IMMA (Matrix-Memory Equilibrium Propagation) es una arquitectura de 13 capas desarrollada por SnapKitty West / SNAPKITTYWEST que propone un cambio radical en la regla de aprendizaje: en lugar de retropropagacion (backprop), emplea Matrix-Memory Equilibrium Propagation (MMEP), una actualizacion local de dos fases de estilo Hebbian, sin cinta de gradientes ni transporte de pesos. El modelo se presenta como una bifurcacion de la linea evolutiva dominante del deep learning y esta orientado a generacion de texto, agentes y verificacion formal.

El nucleo del modelo es una celda de memoria matricial CIFG que mantiene un estado completo de dimension d x d y recupera informacion mediante inversion de sumas. La arquitectura incorpora un router con restriccion de entropia (H(alpha) <= 0.20 nats), proyeccion espectral para garantizar contraccion, una activacion SmoothLeaky con especificacion formal de cuatro axiomas y actores perceptron booleanos verificados. Todo ello se apoya en siete kernels CUDA escritos para sm_86 (RTX 3080) y en una formalizacion en Lean 4 con libro de pruebas verificado por maquina.

Es relevante por su propuesta metodologica: entrenamiento sin Adam ni SGD, con reglas locales y verificacion formal del comportamiento del router. Sin embargo, el repositorio de Hugging Face tiene 0.0 GB y la propia model card indica que los pesos preentrenados estan pendientes; se liberan arquitectura y codigo, no un checkpoint utilizable. El numero de descargas (15) y likes (0) refleja que es un proyecto incipiente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer modificado de 13 capas con celda de memoria matricial CIFG y regla de aprendizaje MMEP (custom-architecture, model_type: burt-imma) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE declarado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | SnapKitty Tri-License (codigo AGPL-3.0 para uso open source; licencia comercial propietaria separada) |
| Formato de pesos | no disponible (repo de 0.0 GB; pesos pendientes) |

## Arquitectura y entrenamiento

La arquitectura consta de 13 capas y sustituye el mecanismo de atencion estandar por una celda de memoria matricial CIFG con estado completo d x d, actualizada mediante la formula C_t = f_t * C_{t-1} + (1 - f_t) * (v_t outer k_t), con recuperacion por inversion de sumas. La regla de aprendizaje MMEP es bifasica y localmente computable: no requiere cinta de gradientes ni transporte de pesos, lo que la aleja del linaje backprop. Se complementa con un router de entropia restringida (cota de 0.20 nats, formalizada en Lean 4), proyeccion espectral que actua como garantia de relajacion contractiva, activacion SmoothLeaky con especificacion de cuatro axiomas y actores perceptron booleanos verificados frente a los postulados de Huntington.

El entrenamiento se realizo sobre hardware RTX 3080 (sm_86) con siete kernels CUDA personalizados y la regla MMEP en lugar de Adam o SGD. El corpus declarado es SNAPKITTYWEST/sovereign-training-corpus, pero no se especifican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La model card indica explicitamente que se liberan arquitectura y codigo, mientras que los pesos preentrenados estan pendientes. El proyecto incluye once papers (ocho en Zenodo y tres en LaTeX dentro del repositorio) sobre kernels verificados multi-ISA, compiladores NAND-canonical con tipos refinados y cotas de entropia verificadas.

## Capacidades

- Generacion de texto en ingles, segun el pipeline declarado (text-generation).
- Razonamiento con reglas de aprendizaje locales y memoria matricial de estado completo.
- Soporte declarado para agentes y razonamiento multi-paso (tags: agents).
- Verificacion formal integrada: formalizacion Lean 4 y libro de pruebas verificado por maquina.
- Routing determinista con cota de entropia verificada (H(alpha) <= 0.20 nats).
- Orientacion a Python como lenguaje de referencia en el ecosistema del proyecto.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Investigacion en reglas de aprendizaje alternativas a backprop: el modelo sirve como banco de pruebas para estudiar actualizaciones locales de dos fases (MMEP) y comparar estabilidad y convergencia frente a SGD/Adam en tareas de generacion.
- Verificacion formal de sistemas de IA: la formalizacion en Lean 4 y la cota de entropia del router permiten integrar BURT-IMMA en flujos donde se exige evidencia machine-checked del comportamiento del enrutador, por ejemplo en auditorias de agentes.
- Prototipado de agentes con routing determinista: el router con H(alpha) <= 0.20 nats es adecuado para pipelines donde se necesita baja entropia en la seleccion de acciones y trazabilidad del veredicto.
- Experimentacion con memoria matricial de contexto: la celda CIFG de estado d x d puede emplearse para estudiar retencion de informacion a largo plazo en secuencias, sin depender de atencion cuadratica clasica.
- Desarrollo de kernels CUDA y compiladores verificados: los siete kernels sm_86 y los papers GDR-9 y LiquidOps son material directamente reutilizable para investigacion en stacks multi-ISA y compilacion de data-plane.
- Docencia y divulgacion sobre alternativas a backprop: al liberarse arquitectura y codigo (aunque no pesos), el repositorio permite reproducir el diseno y estudiar la implementacion de referencia en PyTorch/transformers.
- Evaluacion de licenciamiento dual AGPL/comercial: util como caso practico para equipos que necesitan decidir entre obligaciones de red de AGPL-3.0 y una licencia propietaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara la metrica `perplexity` en los metadatos, sin valores numericos, y no incluye comparaciones con MMLU, HumanEval, GSM8K ni otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay recuento de parametros ni pesos publicados).
- GPU de referencia en entrenamiento: RTX 3080 (sm_86), segun la model card.
- GPU recomendadas: no disponible; los kernels estan compilados para sm_86, lo que sugiere RTX 30-series como objetivo minimo.
- Compatibilidad con GPU de consumo: probablemente si para la arquitectura de referencia, pero no verificable sin pesos.
- Opciones de despliegue: transformers (library_name declarado); vLLM, llama.cpp, Ollama y TGI no estan confirmados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (arquitecturas sin backprop con memoria matricial y verificacion formal). Como referencia de categoria generica de generacion de texto en transformers, podrian citarse familias como GPT-2 o Llama, pero no se dispone de datos de parametros, contexto ni rendimiento de BURT-IMMA para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- Pesos preentrenados pendientes: el repositorio ocupa 0.0 GB y la model card confirma que solo se liberan arquitectura y codigo; no es desplegable como modelo de inferencia hoy.
- Ausencia total de benchmarks: no hay evidencia cuantitativa de calidad, perplexity ni rendimiento en tareas.
- Idioma limitado al ingles; sin soporte multilingue declarado.
- Longitud de contexto y recuento de parametros no especificados, lo que impide dimensionar el despliegue.
- Riesgo de alucinacion: inherente a cualquier modelo generativo, agravado por la falta de evaluacion publicada.
- Sesgos: no documentados; el corpus soberano no describe composicion ni filtrado.
- Licencia: AGPL-3.0 para uso open source con obligaciones de red; el uso comercial requiere licencia propietaria de Snapkitty Collective LLC, con contacto por correo. Verificar compatibilidad antes de integrar en productos.
- Madurez del proyecto: 15 descargas y 0 likes; ecosistema muy incipiente, sin garantias de mantenimiento.
- Los papers estan dirigidos a venues (SC/MLSys, PLDI/ICFP, FM/CAV) pero no se confirma aceptacion; tratar los resultados como preprints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Snapkitty/burt-imma
- Repositorio GitHub: https://github.com/SNAPKITTYWEST/burt-imma
- Licencia: https://huggingface.co/Snapkitty/burt-imma/blob/main/LICENSE.tri
- Dataset de entrenamiento: https://huggingface.co/datasets/SNAPKITTYWEST/sovereign-training-corpus
- Contacto de licencia comercial: mailto:A.parr@belespritdaccord.uk
- Papers Zenodo (8 DOIs): referenciados en el README de sovereign-engine-v2 (no se incluye URL directa en la informacion disponible)
