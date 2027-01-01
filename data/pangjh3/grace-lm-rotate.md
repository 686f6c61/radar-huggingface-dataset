# pangjh3/GRACE-LM-Rotate

## Resumen

GRACE-LM-Rotate es un modelo de lenguaje base en ingles desarrollado por Jianhui Pang (usuario pangjh3) que explora la atencion dispersa temporal (temporal sparse attention). Se construye mediante continuacion del preentrenamiento de SmolLM2-135M durante 50.003.968 tokens adicionales, aplicando la politica de muestreo RotateKV para seleccionar posiciones remotas del contexto. Con 134.515.008 parametros y arquitectura LlamaForCausalLM con embeddings atados, es un checkpoint de investigacion destinado a estudiar como afecta el acceso restringido al contexto al rendimiento del modelo.

El modelo es relevante ahora porque propone una alternativa concreta al coste cuadratico de la atencion completa: en lugar de leer todo el contexto previo, lee una ventana reciente mas un numero fijo de posiciones remotas muestreadas sin reemplazo dentro de cada ciclo. Con 32 lecturas remotas por cabeza KV obtiene una perplejidad de 20,526 frente a 24,564 del contexto solo reciente, aunque queda lejos del rendimiento denso del modelo base (perplejidad densa de 12,720 en SmolLM2-135M original).

Su valor practico es limitado por estar orientado a investigacion, pero ofrece un caso reproducible y de bajo coste computacional para experimentar con politicas de atencion dispersa, comparar RotateKV frente a RandomKV y servir como base para escalar la tecnica a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal, embeddings atados), 30 capas, hidden size 576, 9 cabezas de consulta, 3 cabezas KV, vocabulario 49.152 |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 posiciones configuradas; 4.096 tokens por documento en entrenamiento; prefijo denso de 512 tokens, ventana reciente de hasta 64 tokens y hasta 128 posiciones remotas por cabeza KV en inferencia |
| Tipos de cuantizacion | no disponible (los ejemplos de la model card usan FP32 y FP16 en el paper) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M y aplica continuacion de preentrenamiento con todos los parametros actualizados. Tras la posicion 511 el prefijo denso de 512 tokens deja de leerse de forma completa: la ventana local comienza en la posicion 512 e incluye la consulta actual, mientras que las posiciones antiguas entran en un pool remoto a medida que salen de la ventana. Bajo RotateKV, ese pool se muestrea sin reemplazo dentro de cada ciclo; cuando el pool se agota comienza un ciclo nuevo, y si una consulta cruza la frontera del ciclo sigue leyendo posiciones distintas. Cada capa y cada cabeza KV mantiene su propio calendario de muestreo, y tres cabezas de consulta comparten cada cabeza KV. Las posiciones absolutas no cambian.

El entrenamiento se realizo sobre 4 crops de FinePDFs-Edu (eng_Latn) y 4 crops de FineWeb-Edu (sample-10BT) por actualizacion, con objetivo de entropia cruzada por token siguiente sobre los 4.095 targets de cada crop. Fueron 1.526 actualizaciones y 12.208 crops de un solo documento con semilla 42, parametros en FP32 con autocast BF16. El optimizador fue AdamW con LR pico de 2e-5, betas (0,9, 0,95), decaimiento de peso 0,1 y recorte de norma de gradiente a 1,0, con un 3% de calentamiento lineal y decaimiento coseno hasta el 10% del pico.

Un detalle importante para el uso: al cargar el checkpoint con Transformers estandar se obtiene atencion densa. La politica dispersa vive en el decoder de referencia incluido en el repositorio, no en los pesos; se puede cambiar la politica de inferencia (rotate, random o recent) sin modificar los pesos.

## Capacidades

- Generacion de texto causal en ingles, con objetivo de prediccion del token siguiente.
- Soporte para decodificacion dispersa mediante el modulo `grace_lm` incluido en el repositorio (politicas rotate, random y recent).
- Evaluacion de recuperacion de hechos con puntuacion de cuatro opciones (four-choice scoring) y generacion libre greedy (exact match).
- Comparacion controlada de politicas de atencion sin reentrenar (RotateKV, RandomKV, solo reciente, densa).
- Compatibilidad con la libreria `transformers` (text-generation) en modo denso.
- No dispone de tool calling, funcionamiento como agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en atencion dispersa: usar el modelo como banco de pruebas de bajo coste para medir perplejidad y recuperacion bajo distintas politicas (rotate, random, recent) con los mismos pesos, sin necesidad de reentrenar.
- Reproduccion de resultados del informe tecnico Part I: ejecutar el ejemplo incluido (`grace_lm.demo`) con prompts largos de 591 tokens que exceden el prefijo denso y comparar perplejidad entre politicas con semilla fija.
- Desarrollo de kernels y samplers: validar implementaciones optimizadas frente al sampler portable en Python, usando las cifras de referencia (PPL 20,526 con RotateKV-32) como criterio de correccion.
- Docencia y divulgacion sobre mecanismos de atencion: servir como ejemplo didactico y ejecutable de como un pool de posiciones remotas crece durante el decodificado y de como cada cabeza KV puede tener un calendario de muestreo independiente.
- Pruebas de integracion en pipelines con Transformers: verificar la carga en modo denso con `AutoModelForCausalLM` y conectar el checkpoint a `text-generation-inference` o endpoints compatibles, dado que el repo esta marcado como compatible con endpoints.
- Punto de partida para continuar el preentrenamiento: reutilizar los pesos y el codigo de la politica como base para experimentos de adaptacion dispersa con modelos de mayor tamano o con otros dominios de datos.

## Benchmarks y rendimiento

Los resultados publicados corresponden al mismo conjunto de pesos evaluados con distintas politicas de inferencia. La perplejidad se mide sobre los ultimos 512 tokens objetivo de 128 documentos retenidos de longitud 4.096. La recuperacion usa 100 pares de preguntas naturales derivados de SQuAD v1.1 y 100 pares de un solo hecho, con 400 prompts de 4.096 tokens; el azar en cuatro opciones es del 25% y los empates en la primera posicion valen medio punto. Exact Match compara la primera linea normalizada de una generacion greedy, deteniendose en salto de linea, EOS o 16 tokens generados.

| Inferencia | Lecturas remotas por cabeza KV | PPL (menor mejor) | Precision cuatro opciones | Greedy EM |
|---|---:|---:|---:|---:|
| Densa | Todas | 15,452 | 47,63% | 4,50% |
| Solo reciente | 0 | 24,564 | 30,00% | 1,75% |
| Estatica | 32 | 21,665 | 31,42% | no evaluado |
| RandomKV | 32 | 20,555 | 31,08% | no evaluado |
| RotateKV | 32 | 20,526 | 31,25% | 1,50% |
| RandomKV | 128 | 18,089 | 31,08% | no evaluado |
| RotateKV | 128 | 18,062 | 30,58% | no evaluado |

Referencia del modelo base sin adaptar: SmolLM2-135M original obtiene PPL densa de 12,720 y PPL de 122,001 con RotateKV-32, lo que indica que la adaptacion dispersa permite al modelo usar lecturas remotas a cambio de perder calidad en modo denso.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 0,5 GB en el Hub en safetensors (FP32/BF16 segun pesos), por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas, incluso en CPU.
- GPU recomendadas: cualquier GPU moderna; no requiere A100, H100 ni RTX 4090. Una GTX 1660, RTX 3050 o incluso inferencia en CPU son suficientes.
- Cab en GPU consumer: si, en practicamente todas las GPU consumer actuales y en muchas integradas.
- Opciones de despliegue: `transformers` en modo denso (sin codigo personalizado), endpoints compatibles y text-generation-inference segun los tags del repo; el modo disperso requiere el decoder de referencia `grace_lm` incluido en el repositorio, con Python 3.11 o superior, torch >=2.6 <3, transformers >=5.0 <6, numpy >=2 <3 y huggingface_hub >=1 <2.
- Latencia y throughput estimados: no disponible. La model card advierte que el ejemplo usa un sampler portable en Python y que el paper usa kernels optimizados y evaluacion en FP16, por lo que las semillas iguales entre implementaciones no garantizan mascaras identicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| GRACE-LM-Rotate | 134.515.008 | 8.192 configurado, 4.096 en entrenamiento | Apache 2.0 | Hugging Face (pangjh3/GRACE-LM-Rotate) | Adaptacion dispersa de SmolLM2-135M; PPL densa 15,452 |
| GRACE-LM-Random | no disponible en la informacion proporcionada | no disponible | Apache 2.0 | Hugging Face (pangjh3/GRACE-LM-Random) | Checkpoint companero con politica RandomKV |
| SmolLM2-135M | 135M (modelo base) | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face (HuggingFaceTB/SmolLM2-135M) | Modelo base sin adaptar; PPL densa 12,720 y RotateKV-32 de 122,001 |

## Limitaciones y advertencias

- La mejora en prediccion de palabras con RotateKV no establece una recuperacion fiable de hechos anteriores; la exactitud en recuperacion (30-31% en cuatro opciones frente al 25% del azar) es baja.
- La adaptacion dispersa implica una perdida de calidad en modo denso: PPL densa de 15,452 frente a 12,720 del SmolLM2-135M original.
- Solo soporta ingles; no hay datos de rendimiento multilingue.
- El modelo es de investigacion y no se recomienda su uso en produccion para tareas que requieran recuperacion fiable de informacion del contexto.
- Cargar el checkpoint con Transformers estandar da atencion densa; la politica dispersa solo se aplica con el decoder de referencia del repositorio.
- Diferencias entre el sampler portable en Python y los kernels optimizados del paper pueden producir mascaras distintas con la misma semilla.
- Riesgo de alucinacion propio de un modelo de 134M de parametros con preentrenamiento limitado a 50 millones de tokens adicionales; no se han publicado evaluaciones de seguridad ni de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero no se han publicado garantias ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/pangjh3/GRACE-LM-Rotate
- Checkpoint companero: https://huggingface.co/pangjh3/GRACE-LM-Random
- Codigo: https://github.com/pangjh3/GRACE-LM
- Informe tecnico Part I: https://github.com/pangjh3/GRACE-LM/blob/main/paper/GRACE-LM-Part-I.pdf
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Dataset FinePDFs-Edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
