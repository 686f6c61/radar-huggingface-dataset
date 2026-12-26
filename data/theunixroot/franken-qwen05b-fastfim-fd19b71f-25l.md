# Theunixroot/franken-qwen05b-fastfim-fd19b71f-25L

## Resumen
`franken-qwen05b-fastfim-fd19b71f-25L` es un modelo de lenguaje de 508,9 millones de parámetros obtenido mediante fusión evolutiva (*frankenmerge*) de `Qwen/Qwen2.5-0.5B-Instruct` y `Qwen/Qwen2.5-Coder-0.5B-Instruct`. Lo publica el usuario de Hugging Face Theunixroot y está especializado en *fill-in-the-middle* (FIM), es decir, completar huecos de código dentro de un fichero existente, manteniendo además capacidad conversacional heredada del modelo base Instruct.

La arquitectura subyacente es un transformer `Qwen2ForCausalLM` estándar (carga con `trust_remote_code=False`) ampliado a 25 capas frente a las 24 de los modelos de origen. El proceso de evolución se ejecutó de forma local y sin coste de API sobre una única GPU NVIDIA GeForce GTX 1050 de 2 GB (Pascal `sm_61`) con la herramienta `franken-evo`, y el genoma declarativo completo se distribuye como `genome.json` para garantizar reproducibilidad.

Su relevancia radica en que demuestra una vía de especialización de modelos pequeños sin entrenamiento por gradientes: combinando capas de dos checkpoints de 0,5B y evaluando con arneses deterministas y aislados, consigue superar a ambos progenitores en el conjunto ciego G3 (43,2 % frente a 38,6 % y 36,4 %), con un rendimiento FIM de 50,0 % en G3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (`Qwen2ForCausalLM`), 25 capas; 21 capas puras Coder, 4 fusiones lineales Instruct/Coder (22,2 % Instruct + 77,8 % Coder) en L18-L21, 1 paso en bucle en `step[9]`, una subcapa podada a ceros (`step[19].alpha_mlp=0.0`) |
| Parametros totales | 508.945.152 (metadatos del Hub); ~508M en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors en este repo; compaña GGUF con BF16, Q8_0 y Q4_K_M en el repositorio GGUF del mismo autor |
| Idiomas soportados | no disponible (los tags del Hub no declaran idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` en bfloat16 (`970,77 MiB`; `sha256: bfadc0b9b55ab31e21e1617a63f9158ccc61b33e6724de0006324e2fb3b40016`) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen2.5-Coder-0.5B-Instruct` como esqueleto (`embed_src=Coder`) con las capas `[0, 1, 23]` protegidas. Sobre esa base se aplica, en este orden, la línea evolutiva `insert_loop` (24→25 capas con un paso recurrente `loop_1` en `step[9]`), `continuous_refine`, `blend_linear` —que introduce cuatro fusiones lineales con peso `t=0,778` entre capas Coder e Instruct— y `prune_sublayer`, que lleva `alpha_mlp` a 0,0 en `step[19]` (subcapa `down_proj`). El resultado se exporta en FP32 con plegado de alfa y se castea a bfloat16 sin diferencia (`max_abs_diff = 0.0` frente a `VirtualFrankenModel`).

No hay entrenamiento por gradientes: el linaje se describe como *zero-gradient / evolutionary-merge*, es decir, búsqueda evolutiva de combinaciones de capas y transformaciones. La evaluación se realizó con decodificación voraz (`temp=0`) íntegramente local, en FP32, sobre dos conjuntos: `Evo` (`N=84`, con subconjuntos FIM de 36, JSON de 26 y Formal de 22) y un conjunto ciego `G3` (`N=44`, con FIM de 18, JSON de 12 y Formal de 14) en `holdout_suite.json`, aislado por AST y nunca leído durante la evolución. Con `N=44`, cada caso equivale a 2,27 puntos porcentuales.

## Capacidades
- Generación de texto en formato código y conversacional, heredada de los dos modelos base Qwen2.5-0.5B.
- Relleno de huecos de código (*fill-in-the-middle*) con los tokenizadores especiales `fim_prefix`, `fim_suffix` y `fim_middle`.
- Generación de JSON estructurado (con la salvedad de que tiende a envolver el JSON estricto en bloques de código Markdown).
- Razonamiento formal en el arnés de evaluación `Formal` (50,0 % en G3).
- Capacidad conversacional multiturno del progenitor Instruct, aunque no es el foco principal del modelo.
- Carga directa con `transformers` sin `trust_remote_code`, compatible con text-generation-inference y endpoints compatibles según los tags del Hub.
- No hay soporte declarado de tool calling, agentes, visión ni audio.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso
- Autocompletado en editores de código: el modelo acepta un prompt FIM con prefijo, sufijo y marcador de hueco y devuelve la inserción; su alineamiento con el progenitor Coder y el bucle añadido están pensados para este flujo de baja latencia en hardware modesto.
- Integración en pipelines de generación asistida de pruebas unitarias: dado un fichero de test con un hueco, completar las aserciones; el rendimiento FIM del 50,0 % en el conjunto ciego lo hace viable para candidatos que luego se filtran compilando y ejecutando.
- Despliegue en entornos con 2 GB de VRAM: mediante el build `Q8_0` o `Q4_K_M` del repositorio GGUF puede ejecutarse en GPUs Pascal `sm_61` como la GTX 1050 usada en su creación, o en CPU vía `llama.cpp`/Ollama.
- Prototipado de asistentes de chat muy ligeros: al conservar 4 fusiones con 22,2 % de Instruct, mantiene cierta capacidad conversacional y de preguntas-respuestas para demos o pruebas de integración.
- Extracción de campos en JSON: puede generar objetos JSON a partir de texto, aunque conviene añadir una capa de limpieza que elimine las vallas Markdown; el autor recomienda un modelo hermano para JSON estricto.
- Evaluación experimental de técnicas de fusión evolutiva: el repo incluye `genome.json`, lo que permite reproducir el linaje y comparar configuraciones en investigación sobre merges sin gradientes.
- Generación de completados en tareas de educación y tutoriales: para entornos sin GPU de gama alta, sirve como motor de completado de fragmentos cortos en documentación técnica.

## Benchmarks y rendimiento

Las evaluaciones del autor son locales, voraces y deterministas, en FP32. Con `N=44` en G3, cada caso son 2,27 puntos.

| Modelo | L | Evo (84) | Evo FIM (36) | Evo JSON (26) | Evo Formal (22) | G3 (44) | G3 FIM (18) | G3 JSON (12) | G3 Formal (14) | Gap Evo→G3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct | 24 | 30/84 (35,7 %) | 0/36 (0,0 %) | 19/26 (73,1 %) | 11/22 (50,0 %) | 17/44 (38,6 %) | 2/18 (11,1 %) | 9/12 (75,0 %) | 6/14 (42,9 %) | +2,9 pts |
| Qwen2.5-Coder-0.5B-Instruct | 24 | 33/84 (39,3 %) | 23/36 (63,9 %) | 0/26 (0,0 %) | 10/22 (45,5 %) | 16/44 (36,4 %) | 8/18 (44,4 %) | 0/12 (0,0 %) | 8/14 (57,1 %) | -2,9 pts |
| franken-qwen05b-fastfim-fd19b71f-25L | 25 | 34/84 (40,5 %) | 14/36 (38,9 %) | 12/26 (46,2 %) | 8/22 (36,4 %) | 19/44 (43,2 %) | 9/18 (50,0 %) | 3/12 (25,0 %) | 7/14 (50,0 %) | +2,7 pts |

No se han publicado resultados de benchmarks externos estándar (MMLU, HumanEval, GSM8K) en la información disponible. Destaca que el modelo supera a ambos progenitores en FIM sobre G3 (50,0 % frente a 44,4 % del Coder y 11,1 % del Instruct) y en la puntuación global de G3, aunque queda por debajo del Instruct puro en JSON (25,0 % frente a 75,0 %).

## Requisitos de hardware
- VRAM estimada en BF16: unos 2 GB de pesos (repo de 1,0 GB por el formateo de safetensors; 970,77 MiB solo de pesos) más activaciones y caché KV; en la práctica requiere algo más de 2 GB para margen.
- Cuantizaciones GGUF disponibles: `Q8_0` (recomendada por el autor para precisión FIM) y `Q4_K_M`, pensadas para GPU Pascal de 2 GB o para CPU.
- GPU probada por el autor: NVIDIA GeForce GTX 1050 de 2 GB (Pascal `sm_61`); con los builds cuantizados encaja en GPUs consumer muy modestas.
- GPUs recomendadas: cualquier GPU con 3-4 GB de VRAM o más para BF16 (por ejemplo RTX 3050 8 GB, GTX 1660, T4); A100 o H100 no son necesarias ni aportan ventajas proporcionales al tamaño.
- Opciones de despliegue: `transformers` (probado en `bfloat16`), `llama.cpp` y Ollama con los GGUF, text-generation-inference y endpoints compatibles según los tags.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | FIM (G3) | Global (G3) | Licencia |
|---|---:|---:|---|---:|---:|---|
| franken-qwen05b-fastfim-fd19b71f-25L | 508,9M | 25 | no disponible | 50,0 % | 43,2 % | Apache-2.0 |
| Qwen2.5-0.5B-Instruct | ~0,49B | 24 | no disponible | 11,1 % | 38,6 % | Apache-2.0 |
| Qwen2.5-Coder-0.5B-Instruct | ~0,49B | 24 | no disponible | 44,4 % | 36,4 % | Apache-2.0 |

Los tres comparten licencia Apache-2.0 y están disponibles en Hugging Face; la comparativa se limita a los progenitores declarados por el autor, sin datos comparativos con otros modelos de fusión de esta escala.

## Limitaciones y advertencias
- Escala de 0,5B: rendimiento limitado en tareas complejas de razonamiento, generación larga y código profesional; el propio autor advierte de la naturaleza finita del arnés de evaluación (`N=44` ciego, donde un acierto vale 2,27 puntos), por lo que las diferencias porcentuales tienen alta varianza.
- JSON: tiende a envolver el JSON estricto en bloques Markdown (` ```json ... ``` `); el autor recomienda el modelo hermano `franken-qwen05b-hybrid-10f9e1eb-30L` para JSON crudo.
- FIM: aunque mejora al Coder en G3 (50,0 % frente a 44,4 %), cae notablemente en el conjunto Evo (38,9 % frente a 63,9 %); el comportamiento no es homogéneo entre dominios.
- Idiomas: no se declaran idiomas soportados en los tags; no hay garantía de calidad multilingüe, solo lo heredado de los Qwen2.5-0.5B.
- Contexto: no se especifica longitud de contexto en la información disponible; conviene no asumir ventanas largas.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base Qwen2.5; el autor indica que ambos son Apache-2.0.
- Reproducibilidad: el resultado depende de la re-ejecución con FP32 y del `genome.json` incluido; la tolerancia entre BF16 y FP32 reportada (`max_abs_diff=0.37988`) implica ligeras diferencias al cargar en BF16.
- Riesgo de alucinación inherente a un modelo de 0,5B, sin mitigaciones específicas publicadas (no hay datos de RLHF propio).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Theunixroot/franken-qwen05b-fastfim-fd19b71f-25L
- Repositorio GGUF companion: https://huggingface.co/Theunixroot/franken-qwen05b-fastfim-fd19b71f-25L-GGUF
- Herramienta franken-evo: https://github.com/TheUnixRoot/franken-evo
- Modelo hermano para JSON estricto: https://huggingface.co/Theunixroot/franken-qwen05b-hybrid-10f9e1eb-30L
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base Coder: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
