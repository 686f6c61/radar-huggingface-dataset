# Swe-HF/pepfold-models

## Resumen

PepFold es un conjunto de modelos ONNX publicados por Swe-HF para la predicción de estructura de proteinas directamente en el navegador. No se trata de un modelo de lenguaje generativo, sino de un pipeline de plegamiento proteico compuesto por dos redes: un codificador ESM-2 de 650 millones de parametros (procedente de Meta AI, licencia MIT) adaptado con una cabeza de caracteristicas propia, y una red de plegamiento ligera denominada minifold (1,32 millones de parametros) que implementa cuatro bloques Evoformer y un modulo estructural de atención de puntos invariantes de ocho capas.

El objetivo del proyecto es democratizar la inferencia de plegamiento proteico sin infraestructura de servidor: cada visitante descarga los pesos una vez (unos 658 MB en total), los almacena en Cache Storage y ejecuta el modelo localmente mediante ONNX Runtime Web, con aceleración WebGPU o WebAssembly. El reciclaje de la red se gestiona en JavaScript, realimentando las salidas m0, z y cb en cada iteracion.

Es relevante por su enfoque de despliegue: demuestra que un pipeline tipo AlphaFold reducido puede ejecutarse en un navegador de consumo, con una precisión reportada del 60 % de pliegues correctos (TM-score ≥ 0,5) sobre 253 cadenas PDB no vistas de 30 a 80 aminoacidos, y una correlacion de Pearson de 0,94 entre pLDDT predicho y lDDT-Cα real. Los modelos son educativos y de investigacion, no estan pensados para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: ESM-2 650M (transformer codificador) + minifold (4 bloques Evoformer y modulo IPA de 8 capas) |
| Parametros totales | 650 M (ESM-2) + 1,32 M (minifold); en total aproximadamente 651,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de tokens de longitud L+2, sin limite explicito documentado) |
| Tipos de cuantizacion | int8 dinamica para ESM-2; minifold en ONNX sin cuantizar |
| Idiomas soportados | no disponible (modelo de proteinas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (esm2_650m.int8.onnx, minifold_small650.onnx, minifold_small650_mc.onnx) |

## Arquitectura y entrenamiento

El pipeline consta de dos componentes. El primero es ESM-2 650M, el modelo de lenguaje de proteinas de Meta AI, al que se le ha anadido una cabeza de caracteristicas propia de PepFold; se distribuye cuantizado dinamicamente a int8. Sus entradas son tokens [1, L+2] sobre el alfabeto ESM y produce representaciones `single` [L, 1280] y `pair` [L, L, 16]. El segundo componente es minifold, una red de plegamiento de 1,32 M de parametros con cuatro bloques Evoformer y un modulo estructural de atención de puntos invariantes de ocho capas, que realiza una unica iteracion de reciclaje de forma determinista.

Se incluye ademas una variante con dropout Monte-Carlo controlado por una entrada `seed`, utilizada para generar las cuatro muestras del conjunto de modelos. El reciclaje no esta implementado dentro de la red: se ejecuta en JavaScript, llamando a la red una vez por iteracion y realimentando m0, z y cb. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO (no aplicable en este dominio). La autora es Sweta Singh.

## Capacidades

- Prediccion de estructura tridimensional de proteinas de cadena corta (30-80 aminoacidos en la evaluacion reportada).
- Generacion de coordenadas estructurales y estimacion de confianza por residuo (pLDDT).
- Inferencia local en navegador mediante ONNX Runtime Web con WebGPU o WebAssembly.
- Ejecucion determinista con la red base y muestreo estocastico con la variante Monte-Carlo (cuatro muestras).
- Reciclaje configurable en JavaScript, con realimentacion de m0, z y cb.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues de lenguaje natural.

## Casos de uso

- Visualizacion educativa de plegamiento proteico: un estudiante puede abrir la web de PepFold, cargar una secuencia corta y obtener una estructura 3D sin instalar nada, gracias a la inferencia en navegador con WebGPU.
- Analisis exploratorio de variantes: para estudiar el efecto de mutaciones puntuales en peptidos de 30-80 aminoacidos, la variante Monte-Carlo permite generar varias conformaciones y comparar la dispersion de pLDDT.
- Prototipado de pipelines bioinformaticos: investigadores que necesitan una estimacion rapida de estructura antes de lanzar un modelo mayor pueden usar minifold como filtro previo, dado su reducido coste (1,32 M de parametros).
- Docencia en bioinformatica estructural: el codigo y la documentacion en GitHub permiten explicar Evoformer, IPA y reciclaje con un modelo abierto y ejecutable en el aula.
- Demostraciones de inferencia web: sirve como referencia tecnica para integrar modelos ONNX en aplicaciones estáticas con Cache Storage y ONNX Runtime Web.
- Evaluacion de calibracion de confianza: la correlacion reportada entre pLDDT y lDDT-Cα (r = 0,94) permite usar el modelo en estudios sobre estimacion de incertidumbre en plegamiento.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto de evaluacion |
|---|---|---|
| Pliegues correctos (TM-score ≥ 0,5) | 60 % | 253 cadenas PDB no vistas de 30-80 aa |
| Correlacion pLDDT vs lDDT-Cα (Pearson r) | 0,94 | 100 cadenas no vistas |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje en la informacion disponible, al no ser un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso principal (652 MB en int8) cabe holgadamente en GPUs de consumo, y en el navegador se ejecuta sobre la memoria grafica disponible via WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la version en navegador; en servidor, GPUs de consumo como RTX 3060 o superiores son suficientes por el tamano del modelo.
- Cabe en GPU de consumo: si, con amplio margen, dado que el total de pesos ronda los 658 MB.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WebAssembly) para navegador; ONNX Runtime nativo para servidor; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PepFold (este) | 650 M + 1,32 M | no disponible | Plegamiento en navegador, peptidos 30-80 aa | MIT | ONNX en Hugging Face |
| AlphaFold 2 | no disponible en la informacion | no disponible | Plegamiento proteico completo | no disponible en la informacion | Codigo abierto con restricciones |
| ESMFold | no disponible en la informacion | no disponible | Plegamiento basado en ESM-2 | no disponible en la informacion | Pesos publicos |

No se dispone de datos suficientes para una comparacion cuantitativa de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo educativo y de investigacion: no es AlphaFold y no debe usarse con fines clinicos.
- Limitado a cadenas cortas en la evaluacion (30-80 aminoacidos); el comportamiento en proteinas largas no esta documentado.
- Un unico reciclaje determinista en la red base; el reciclaje adicional depende de la implementacion en JavaScript.
- La variante Monte-Carlo introduce estocasticidad, por lo que los resultados varian entre ejecuciones con semillas distintas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion estructural: no documentado; la calibracion de pLDDT (r = 0,94) mitiga parcialmente este riesgo, pero no lo elimina.
- Licencia MIT, permisiva para uso comercial, aunque la autora restringe explicitamente el uso clinico.
- Dependencia de WebGPU para rendimiento en navegador; sin soporte, la ejecucion en WebAssembly puede ser notablemente mas lenta (latencia no documentada).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Swe-HF/pepfold-models
- Demo en Spaces: https://huggingface.co/spaces/Swe-HF/pepfold
- Codigo y documentacion: https://github.com/Swe-9/PepFold
- LinkedIn de la autora: https://www.linkedin.com/in/sweta-singh-2956b1168/
