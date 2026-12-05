# Tom09S/WikiMind-4-5B-E2B-Math-GGUF

## Resumen

WikiMind-4-5B-E2B-Math-GGUF es la distribucion en formato GGUF del modelo WikiMind-4-5B-E2B-Math, un modelo de aproximadamente 4.650 millones de parametros totales (unos 2.000 millones activos) especializado en razonamiento matematico paso a paso. Lo desarrolla Tom09S, un estudiante frances, y parte de la arquitectura Gemma 4 E2B de Google, sobre la que se ha construido la familia WikiMind 4. Esta publicacion concreta son las cuantizaciones llama.cpp del modelo base, pensadas para ejecucion local en CPU y GPU de consumo.

El modelo resuelve el problema de disponer de un razonador matematico compacto y desplegable en hardware modesto: el archivo Q4_K_M ocupa 3,19 GB y se ejecuta con llama.cpp, LM Studio y herramientas equivalentes. La relevancia practica esta en que ofrece una mejora medible en MATH-500 (del 38,8 % al 49,4 % con correccion tolerante) respecto a WikiMind 4 de partida, manteniendo un tamano que cabe en equipos de gama media.

La ficha se centra en la version GGUF. Los idiomas declarados son frances e ingles, la licencia es Apache 2.0 y el repo ocupa 35,4 GB por incluir todas las variantes de cuantizacion. Se recomienda anadir a la instruccion la frase "Please reason step by step, and put your final answer within \boxed{}." y usar temperatura baja (0 a 0,3).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B (familia WikiMind 4); detalles internos no disponibles |
| Parametros totales | 4.647.450.147 |
| Parametros activos | Aproximadamente 2.000 millones (modelo de tipo MoE segun la model card) |
| Longitud de contexto | No disponible (el ejemplo de llama-server usa `-c 4096`) |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Frances, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

WikiMind 4 es una familia de modelos creada por Tom09S a partir de Gemma 4 E2B de Google. El modelo tiene aproximadamente 5.000 millones de parametros totales con unos 2.000 millones activos, lo que encaja con una arquitectura de mezcla de expertos (MoE) o con un diseno de parametros compartidos y activados parcialmente. La model card no detalla la composicion exacta de capas, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La especializacion matematica se ha conseguido mediante ajuste sobre el modelo WikiMind 4 de partida, con un enfoque de razonamiento paso a paso. Las cuantizaciones se generan a partir de un GGUF BF16 y aplican una matriz de importancia (imatrix) construida con texto matematico en frances e ingles a todas las variantes excepto Q8_0. Segun el autor, cada archivo publicado supero una prueba aritmetica (17 x 23) y responde correctamente a la pregunta de identidad "Qui es-tu ?".

## Capacidades

- Generacion de texto conversacional en frances e ingles.
- Razonamiento matematico paso a paso, con instruccion explicita para razonar y entregar la respuesta final dentro de `\boxed{}`.
- Resolucion de problemas aritmeticos y de competicion (GSM8K, MATH-500).
- Razonamiento multi-paso, sensible a la cuantizacion: las variantes Q3 y Q2 degradan especialmente este comportamiento.
- Compatibilidad con herramientas que cargan GGUF: llama.cpp, LM Studio y equivalentes, con soporte de plantilla Jinja (`--jinja`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en resolucion de problemas matematicos: el modelo razona paso a paso y devuelve la respuesta en `\boxed{}`, util para herramientas educativas que necesitan mostrar el desarrollo y validar el resultado final.
- Tutoria de matematicas en frances e ingles: con temperatura baja (0 a 0,3) y la instruccion recomendada, sirve para explicar ejercicios de nivel escolar y preuniversitario en entornos sin conexion.
- Ejecucion local en portatiles y equipos sin GPU dedicada: el Q4_K_M (3,19 GB) corre en CPU con llama.cpp a unas 14,6 tok/s, suficiente para uso interactivo.
- Integracion en pipelines de evaluacion de razonamiento: al ser un GGUF ligero, permite desplegar un verificador o generador de soluciones matematicas en lote sobre infraestructura modesta.
- Prototipado de asistentes conversacionales bilingues frances/ingles: el modelo mantiene identidad y responde a preguntas de presentacion, lo que facilita pruebas de personalidad y formato.
- Servidor de inferencia local con llama-server: `llama-server -hf ... --jinja -c 4096` levanta un endpoint compatible con clientes habituales para demos y pruebas de integracion.
- Despliegue en entornos aislados o con requisitos de privacidad: al ejecutarse completamente en local y con licencia Apache 2.0, es apto para escenarios donde no se pueden enviar datos a la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparacion con WikiMind 4 de partida y control de cuantizacion):

| Metrica | WikiMind 4 base | WikiMind-4-5B-E2B-Math | Q8_0 (60 problemas) | Q4_K_M (60 problemas) |
|---|---|---|---|---|
| MATH-500 | 38,8 % | 49,4 % (correccion tolerante) | 61,7 % | 68,3 % |
| GSM8K | 78,4 % | 72,4 % | 83,3 % | 83,3 % |
| Velocidad CPU | no disponible | no disponible | 13,5 tok/s | 14,6 tok/s |

Notas: la comparacion base frente a Math usa correccion tolerante; el control de cuantizacion emplea 60 problemas aleatorios fuera de las evaluaciones y el verificador math-verify, con incertidumbre de varios puntos. El autor advierte que no es una medida absoluta. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q2_K 2,79 GB; IQ3_M 2,92 GB; Q3_K_M 2,98 GB; IQ4_XS 3,08 GB; Q4_K_S 3,13 GB; Q4_K_M 3,19 GB; Q5_K_S 3,35 GB; Q5_K_M 3,38 GB; Q6_K 3,58 GB; Q8_0 4,62 GB.
- Cabe en GPU de consumo: cualquier tarjeta con 6 GB o mas puede alojar Q4_K_M o Q5_K_M; Q8_0 requiere unos 5 GB libres. Tambien funciona en CPU pura.
- GPU recomendadas: no hay recomendaciones explicitas del autor. Por tamano, RTX 3060/4060 (8-12 GB) o superiores son suficientes; A100/H100 no son necesarias.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio y herramientas equivalentes que reconozcan la arquitectura.
- Latencia y throughput: medidos en CPU, 13,5 tok/s con Q8_0 y 14,6 tok/s con Q4_K_M. No hay datos de throughput en GPU.
- Contexto de ejemplo: el autor usa `-c 4096` en llama-server; la longitud maxima de contexto del modelo no esta documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WikiMind-4-5B-E2B-Math-GGUF | 4,65 B totales / ~2 B activos | No disponible | Matematicas, fr/en | Apache 2.0 | GGUF en HF |
| Gemma 4 E2B (modelo de partida) | No disponible en la informacion | No disponible | Generalista | No disponible en la informacion | Pesos originales de Google |
| WikiMind 4 (sin ajuste Math) | ~5 B / ~2 B activos | No disponible | Generalista | Apache 2.0 | HF |

La model card solo aporta comparacion directa con WikiMind 4 de partida (MATH-500 38,8 % frente a 49,4 %; GSM8K 78,4 % frente a 72,4 %). No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste mejora MATH-500 pero empeora GSM8K respecto al modelo de partida (de 78,4 % a 72,4 %), por lo que no es una mejora uniforme.
- Las cuantizaciones Q2 y Q3 degradan el razonamiento multi-paso; el autor recomienda evitarlas para matematicas.
- El control de cuantizacion se basa en solo 60 problemas, con incertidumbre de varios puntos porcentuales; no debe interpretarse como una medida absoluta.
- Idiomas limitados a frances e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en problemas largos o con pasos encadenados.
- Requiere instruccion explicita de razonamiento paso a paso y temperatura baja para funcionar de forma fiable.
- La model card no documenta sesgos conocidos, composicion del dataset ni limites de contexto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 E2B de Google, no detalladas en la informacion disponible.
- El repo ocupa 35,4 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Tom09S/WikiMind-4-5B-E2B-Math-GGUF
- Modelo base: https://huggingface.co/Tom09S/WikiMind-4-5B-E2B-Math
- Grafico de resultados: assets/wikimind-math-bench.png (incluido en el repo)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
