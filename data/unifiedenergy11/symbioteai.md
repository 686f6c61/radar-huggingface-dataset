# unifiedenergy11/SymbioteAI

## Resumen

SymbioteAI (identificado en su model card como SymbioteOS v80.0, "108-Organ Tri-Species Cognitive OS") es un proyecto publicado por el usuario unifiedenergy11 en Hugging Face bajo licencia MIT. No se trata de un modelo de lenguaje convencional con pesos entrenados y evaluables, sino de un sistema cognitivo local que combina infraestructura de software (108 "organos" deterministicos), verificacion formal con Z3 y una arquitectura tri-especie que reparte la carga entre GPU, CPU y NPU. El repositorio pesa 0,2 GB y declara la libreria `symbioteos`, con etiquetas que apuntan a Mamba, Qwen, genomica, biologia de sistemas y computacion fotónica.

La propuesta del autor es ejecutar un sistema de razonamiento y sintesis de imagenes de forma totalmente local sobre hardware heterogeneo de consumo (menciona un AMD ROG Flow Z13 con Radeon 8060S, Ryzen AI MAX+ 395 y NPU XDNA 2 de 50 TOPS), evitando depender de la nube. El sistema declara integrar un Transformer/DeltaNet (`Qwen4-35B-A3B`) en GPU, un `Mamba-370M` en CPU como "centinela" y un testigo semantico de 384 dimensiones en la NPU, coordinados mediante una "Cellular Sheaf" con arbitraje de conflictos por Hodge-Helmholtz.

La relevancia del proyecto es mas experimental que de uso inmediato: propone un patron de verificacion cruzada entre arquitecturas y formalizacion de garantias con SMT, pero la model card no aporta pesos descargables identificables, ni datos de entrenamiento, ni benchmarks reproducibles. A fecha de la ficha tiene 0 descargas y 14 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema mixto: Transformer/DeltaNet (`Qwen4-35B-A3B`, segun la model card) + State-Space Model (`Mamba-370M`) + testigo semantico en NPU, orquestados como "Cellular Sheaf" |
| Parametros totales | No disponible (el repo ocupa 0,2 GB; no se detallan pesos propios del proyecto) |
| Parametros activos | No disponible (la model card cita `Qwen4-35B-A3B` como componente, sin confirmar si se distribuye) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | No disponible |
| Libreria declarada | `symbioteos` |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La model card describe una arquitectura "tri-especie" en la que tres componentes de naturaleza distinta operan sobre silicio heterogeneo: un Transformer/DeltaNet en GPU (`Qwen4-35B-A3B`, con tasas declaradas de 39,4 a 45,2 tok/s), un `Mamba-370M` en CPU con AVX-512 BF16 y un testigo semantico de 384 dimensiones en la NPU XDNA 2. Los tres se integran mediante una "Cellular Sheaf" que compara consenso (`H^0`) frente a obstruccion (`H^1`), y los desacuerdos numericos entre "organos" se resuelven con un arbitro de conflictos Hodge-Helmholtz respaldado por pruebas SMT con Z3 (descrito como "10-Gate Fortress" con resultado PROVEN UNSAT).

Sobre esa base se declaran 108 "organos" deterministicos que ocupan 0,0 MB adicionales de VRAM en Python, incluyendo un "Organ 64" de puntuacion de sobreconfianza, un "Organ 103 Bio-Net" con 36 receptores moleculares y cinetica de Hill, y modulos de adaptacion metaplastica (Hebbian pathways, PID de riesgo conformal, motivos cristalizados y critico persistente al reinicio). No se proporcionan datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset, ni si hubo RLHF o DPO; tampoco se detalla el procedimiento de entrenamiento de los componentes neuronales citados, que parecen ser modelos de terceros reutilizados. Se menciona un motor de sintesis de imagen local a 4096x4096 con fusion Laplacian-Pyramid y un modulo de criptografia con pruebas verificables, pero sin especificacion formal de arquitectura de red.

## Capacidades

- Razonamiento y generacion de texto mediante el componente Transformer/DeltaNet citado (`Qwen4-35B-A3B`), segun la model card.
- Verificacion formal de propiedades mediante Z3 SMT (10 compuertas descritas como probadas).
- Arbitraje de conflictos entre modulos mediante Hodge-Helmholtz y analisis de sheaf celular.
- Modelado de biologia de sistemas y genomica: 36 receptores moleculares con cinetica de Hill.
- Sintesis de imagen local a 4096x4096 con fusion sin costuras (Laplacian-Pyramid) y refinado por estructura anisotropica.
- Adaptacion en memoria (Hebbian, riesgo conformal, motivos cristalizados) sin modificacion de pesos.
- Ejecucion sobre GPU + CPU + NPU de forma local, sin dependencia de la nube.
- Capacidades multilingues: solo ingles declarado.
- No se documenta soporte de tool calling, function calling ni modos de razonamiento extendido mas alla de lo citado.

## Casos de uso

- Verificacion formal de politicas o reglas de negocio: el sistema declara usar Z3 para demostrar invariancia de propiedades, lo que permitiria validar restricciones de seguridad en pipelines internos antes de desplegar cambios.
- Inferencia local en estaciones de trabajo sin conexion: al repartir la carga entre GPU, CPU y NPU, el proyecto apunta a escenarios con requisitos de privacidad donde no se puede enviar datos a la nube.
- Analisis exploratorio en biologia de sistemas: el modulo Bio-Net con cinetica de Hill y receptores moleculares serviria para simulaciones preliminares de redes de senalizacion, siempre que se valide contra datos experimentales.
- Sintesis de imagenes de gran formato en local: el motor "Photonic Apex 4K" estaria orientado a generar imagenes 4096x4096 con ahorro de computo por tiling disperso, util para prototipado visual sin servicios externos.
- Investigacion sobre verificacion cruzada entre arquitecturas: el patron de comparar Transformer, SSM y un testigo en NPU mediante un sheaf celular es un banco de pruebas para estudiar deteccion de desacuerdos y alucinaciones.
- Auditoria de sistemas de IA: los modulos de puntuacion de sobreconfianza y riesgo conformal permitirian registrar y revisar decisiones del sistema en entornos regulados, aunque requeririan validacion independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica cifra de rendimiento declarada es la tasa de generacion del componente `Qwen4-35B-A3B` en el hardware citado (39,4 - 45,2 tok/s), que no constituye un benchmark de calidad. El resto de metricas de la model card (por ejemplo `low_freq_drift = 0.00077`, `H^1_seam = 0.0307`, 372 tests de CPU, 37/37 bundles OVIP) son metricas internas del sistema, no comparables con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card afirma 0,0 MB adicionales de VRAM en Python para los 108 organos, pero no especifica la VRAM necesaria para los componentes neuronales citados (`Qwen4-35B-A3B`, `Mamba-370M`).
- Hardware de referencia citado por el autor: AMD ROG Flow Z13 con Radeon 8060S (64 GB de VRAM unificada), Ryzen AI MAX+ 395 y NPU XDNA 2 de 50 TOPS.
- Compatibilidad con GPU de consumo: no confirmada fuera del hardware AMD citado. No se mencionan NVIDIA, A100, H100 ni RTX 4090.
- Opciones de despliegue: no disponible. La model card no documenta vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es `symbioteos`, sin documentacion de integracion con esos servidores.
- Latencia y throughput: unica cifra declarada, 39,4 - 45,2 tok/s para el componente Transformer en el hardware de referencia. No hay datos de latencia del resto de modulos.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria, ya que el proyecto no se presenta como un modelo de lenguaje estandar sino como un sistema cognitivo compuesto por multiples modulos, algunos de terceros sin version ni identificador verificable. Tampoco se han facilitado datos de benchmarks que permitan establecer comparacion con alternativas.

## Limitaciones y advertencias

- La model card no aporta informacion sobre el entrenamiento: sin datos de corpus, tokens, filtrado ni alineacion, no es posible evaluar sesgos ni calidad esperada.
- No se identifican pesos descargables propios en el repositorio (0,2 GB), por lo que no se puede reproducir el sistema a partir de la informacion disponible.
- El sistema cita componentes de terceros (`Qwen4-35B-A3B`, `Mamba-370M`) sin version fijada ni referencia a sus repositorios, lo que impide verificar las afirmaciones de rendimiento.
- El unico idioma declarado es el ingles; no hay evaluacion multilingue.
- Las cifras de verificacion formal (Z3 PROVEN UNSAT, 372 tests, 37/37 OVIP) se afirman sin enlazar artefactos reproducibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; el propio proyecto declara un modulo de sobreconfianza, pero no aporta mediciones.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero al no haber pesos identificables, la licencia aplica principalmente al codigo del repositorio, no a un modelo entrenado.
- Proyecto en estado experimental con 0 descargas y 14 likes; no hay evidencia de uso en produccion ni de mantenimiento continuo fuera de la actualizacion de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/unifiedenergy11/SymbioteAI
- Documentacion y papers del proyecto: https://jacksonjp0311-gif.github.io/symbioteos/
- Repositorio CORTEX v80.0: https://github.com/jacksonjp0311-gif/cortex-artificial-cognition
