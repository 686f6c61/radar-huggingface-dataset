# odomcl22/Bonsai-V22-Contour-GGUF

## Resumen

Bonsai V22 Contour es una modificacion experimental de la comunidad, realizada sin entrenamiento adicional, sobre el modelo Ternary Bonsai 2.5 27B de Prism ML. El autor, odomcl22, partio de la version V21 Compass y aplico cambios guiados por mediciones de activaciones sobre 95.316 cabeceras de escala existentes en las proyecciones down de las capas 61 y 62 de la red feed-forward, alterando 112 entradas ternarias asociadas a la palabra clave `def` de Python y a las vallas de Markdown. Los 848 tensores restantes son identicos byte a byte a V21.

El objetivo concreto es mejorar el cumplimiento de instrucciones de entrega de codigo: en una evaluacion de seguimiento con ocho especificaciones de funcion y dos plantillas de instruccion, Contour paso 8/8 cuando se pedia Python plano, frente a 0/8 de Compass y del Bonsai original, que anadian vallas de Markdown. Cuando se pedian vallas, los tres pasaron 8/8. El checkpoint de investigacion compacto tiene 26.266.852.864 parametros en 64 capas y ocupa 5.450.437.280 bytes; la distribucion GGUF expande los codigos de escala y rellena con ceros las matrices feed-forward mas estrechas para el runtime de Prism, alcanzando 5.946.820.960 bytes.

Es relevante ahora porque demuestra que modificaciones locales y quirurgicas de pesos ternarios cuantizados pueden cambiar comportamientos de formato observables sin reentrenar, y porque publica auditoria de pesos y script de exportacion reproducibles. El repositorio incluye tambien un proyector de imagen opcional de 314.914.016 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 64 capas con pesos ternarios (PTQ1_0), con extension multimodal mediante proyector de imagen |
| Parametros totales | 26.266.852.864 en el checkpoint compacto de investigacion; 26.895.998.464 segun metadatos del Hub (wepes expandidos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; los ejemplos de ejecucion usan `-c 1024` |
| Tipos de cuantizacion | PTQ1_0 (ternario) para el modelo de lenguaje; Q4_1 para el proyector multimodal opcional |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `Bonsai-V22-Contour-PTQ1_0.gguf`); proyector en GGUF aparte |

## Arquitectura y entrenamiento

Se trata de un transformer de 64 capas derivado de Ternary Bonsai 2.5 27B, con pesos ternarios almacenados en formato PTQ1_0 y soporte de Hadamard en el runtime. La modificacion V22 Contour no implica entrenamiento: parte de V21 Compass y utiliza mediciones de activaciones para revisar 95.316 cabeceras de escala en las proyecciones down feed-forward de las capas 61 y 62. Dentro de ventanas de dos filas de salida se intercambiaron 112 entradas ternarias vinculadas a la palabra clave `def` de Python y a la valla de Markdown. Todos los demas tensores, 848 en total, permanecen identicos byte a byte a V21.

El checkpoint de investigacion compacto ocupa 5.450.437.280 bytes; para la distribucion GGUF se expanden los codigos de escala y se rellenan con ceros las matrices feed-forward mas estrechas, produciendo un archivo de lenguaje de 5.946.820.960 bytes. Se anade un proyector multimodal de 314.914.016 bytes (`Bonsai-2.5-V11-mmproj-Q4_1.gguf`). El runtime necesario es un build fijado de llama.cpp de Prism (`prism-b12368-cefef7c`), con soporte de PTQ1_0 y Hadamard. No se documentan datos de entrenamiento, composicion del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en local mediante llama.cpp.
- Generacion de codigo en Python: la evaluacion se centra en funciones con salida y formato correctos sobre 225 pares de entrada acotados por funcion.
- Cumplimiento estricto de formato de entrega: devuelve Python plano sin vallas de Markdown cuando se solicita (8/8 en la prueba de seguimiento, frente a 0/8 de las variantes base).
- Razonamiento en problemas acotados: 4/11 en la prueba local de razonamiento del autor.
- Seguimiento de instrucciones: 7/11 en la prueba local del autor.
- Capacidad multimodal opcional mediante proyector de imagen en GGUF Q4_1, con rango de tokens de imagen configurable (`--image-min-tokens 36`, `--image-max-tokens 144`).
- Soporte de plantilla de chat ChatML en los ejemplos multimodales.
- Modo de razonamiento desactivable mediante la opcion `--reasoning off` del runtime de Prism.

## Casos de uso

- Generacion de codigo en pipelines automatizados: el modelo devuelve Python sin vallas cuando la instruccion lo exige, lo que permite concatenar la salida directamente en archivos o aplicarla en un paso de CI/CD sin post-procesado de formateo.
- Asistentes de programacion en local: al ejecutarse sobre CPU con llama.cpp y un GGUF de 6,3 GB, puede integrarse en entornos de desarrollo sin GPU dedicada ni conexion a servicios en la nube.
- Evaluacion de tecnicas de edicion de pesos cuantizados: la auditoria de pesos y el script de exportacion publicados permiten reproducir el pipeline de modificacion y comparar deltas a nivel de tensor.
- Pruebas de regresion de comportamiento de modelo: la diferencia entre 8/8 y 0/8 en formato de entrega hace de este checkpoint un caso de estudio controlado para validar harness de evaluacion de instrucciones.
- Prototipado multimodal ligero: con el proyector Q4_1 y `llama-mtmd-cli` se pueden hacer preguntas simples sobre imagenes locales (descripcion de color, elementos basicos) con un presupuesto de 36 a 144 tokens de imagen.
- Investigacion sobre cuantizacion ternaria en llama.cpp: sirve para probar el soporte PTQ1_0 y Hadamard del build de Prism en distintos entornos y plataformas.
- Generacion de texto offline en escritorio: el flujo documentado verifica el SHA256 y ejecuta con `--offline`, util en entornos aislados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 32 problemas locales nuevos (checkpoints compactos de investigacion):

| Evaluacion | Bonsai V22 Contour | V21 Compass | Bonsai original |
|---|---|---|---|
| Codigo | 7/10 | 7/10 | 7/10 |
| Razonamiento | 4/11 | 4/11 | 4/11 |
| Seguimiento de instrucciones | 7/11 | 7/11 | 4/11 |
| Python plano solicitado (8 funciones) | 8/8 | 0/8 | 0/8 |
| Vallas solicitadas (8 funciones) | 8/8 | 8/8 | 8/8 |

La segunda prueba exige formato correcto y salidas validas en 225 pares de entrada acotados por funcion. El autor indica que el objetivo mas amplio del 15 % de mejora sigue sin alcanzarse. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF de lenguaje pesa 5.946.820.960 bytes (unos 5,9 GB); el proyector multimodal anade 314.914.016 bytes. Con cuantizacion PTQ1_0 cabe en GPUs consumer de 8 GB o superiores.
- Los comandos documentados usan ejecucion en CPU (`--device none -ngl 0`), con 4 hilos y contexto de 1024 tokens, lo que confirma viabilidad sin GPU.
- GPUs recomendadas: no se especifican; por volumen de pesos, cualquier GPU con 8 GB o mas (RTX 3070, RTX 4060 Ti, RTX 4090) permitiria cargar el modelo completo. No hay datos de throughput ni latencia publicados.
- Opciones de despliegue: exclusivamente el build fijado de llama.cpp de Prism (`prism-b12368-cefef7c`), con los binarios `llama-cli`, `llama-completion` y `llama-mtmd-cli`. No se documenta soporte en vLLM, Ollama ni TGI.
- Compilacion en macOS: CMake con Xcode Command Line Tools, `-DGGML_METAL=OFF`, objetivos `llama-completion`, `llama-cli` y `llama-mtmd-cli`.
- El modelo esta marcado con la etiqueta `endpoints_compatible` en el Hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai V22 Contour | 26,27 B (compacto) / 26,90 B (Hub) | no disponible | Apache 2.0 | GGUF PTQ1_0 | this repositorio, 0 descargas |
| Ternary Bonsai 2.5 27B | no disponible en la informacion | no disponible | no disponible en la informacion | GGUF | Hugging Face (prism-ml) |
| V21 Compass | no disponible | no disponible | Apache 2.0 (hereda del proyecto) | GGUF PTQ1_0 | no disponible en el Hub bajo este ID |
| Bonsai original | no disponible | no disponible | no disponible en la informacion | GGUF | referenciado en la model card |

Entre las tres variantes comparadas por el autor, la unica diferencia medible es el cumplimiento de la instruccion de Python plano (8/8 frente a 0/8) y el seguimiento de instrucciones (7/11 frente a 4/11 del Bonsai original). Los pesos de V22 difieren de V21 en 112 entradas ternarias de 95.316 cabeceras de escala revisadas.

## Limitaciones y advertencias

- Modelo experimental y marcado como tal; el propio autor indica que el objetivo amplio de mejora del 15 % no se ha alcanzado.
- La mejora medida es estrecha y especifica: cumplimiento de una instruccion de formato de entrega de codigo, no una mejora general de calidad.
- Las evaluaciones se realizaron sobre los checkpoints compactos de investigacion, no sobre el GGUF expandido que se distribuye; el autor lo advierte explicitamente.
- Riesgo de alucinacion no cuantificado; no hay benchmark estandar que lo acote.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados no declarados; el contenido de evaluacion es en ingles y el corpus de prueba es codigo Python.
- Requiere un fork concreto de llama.cpp (build `prism-b12368-cefef7c`) por el soporte de PTQ1_0 y Hadamard; no funciona con builds estandar.
- La primera generacion requiere descarga de binarios o compilacion desde fuente, y la verificacion de integridad mediante `SHA256SUMS`.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, con la obligacion de mantener avisos de atribucion a Prism ML.
- Repositorio sin descargas ni likes en el momento de la consulta; soporte de la comunidad no garantizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/odomcl22/Bonsai-V22-Contour-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Prerelease en GitHub: https://github.com/odomcl22/bonsai-v22-contour/releases/tag/v22.0.0-test.1
- Auditoria de pesos: https://github.com/odomcl22/bonsai-v22-contour/blob/v22.0.0-test.1/audit.json
- Script de exportacion: https://github.com/odomcl22/bonsai-v22-contour/blob/v22.0.0-test.1/export_v22.py
- Binarios de llama.cpp de Prism: https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12368-cefef7c
