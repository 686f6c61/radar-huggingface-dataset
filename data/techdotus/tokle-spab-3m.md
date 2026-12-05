# techdotus/Tokle-SPAB-3M

## Resumen

Tokle-SPAB-3M es un modelo de lenguaje decoder-only de escala muy reducida desarrollado por Tech.us (cuenta de Hugging Face `techdotus`). Su interes no reside en el rendimiento bruto, sino en una innovacion arquitectonica concreta: SPAB (Static Pairwise Attention Bias), una tabla congelada de puntuaciones de asociacion entre pares de tokens construida a partir de Pointwise Mutual Information (PMI) sobre el corpus de entrenamiento y sumada directamente a los logits de atencion antes del softmax. El modelo entrena con 12B tokens y dispone de 2,9M parametros entrenables mas 8,39M parametros congelados de la tabla SPAB, lo que da un total de 11,3M parametros.

La arquitectura es un transformer decoder-only personalizado de 9 capas, `d_model` de 144, 3 cabezas de atencion con multi-query attention (1 KV head), dimension de cabeza 48 y FFN de 432. La longitud de contexto maxima es de 512 tokens y el tokenizador es un BPE de 5.048 tokens. El modelo se distribuye con `custom_code`, por lo que requiere `trust_remote_code=True` para cargarse con Transformers.

Es relevante ahora como artefacto de investigacion para estudiar sesgos inductivos en modelos pequenos: la hipotesis del autor es que inyectar co-ocurrencia estadistica previa en la atencion reduce lo que el modelo debe aprender por si solo. Los resultados publicados, sin embargo, son modestos y el propio autor lo describe como un objeto de estudio, no como un asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizado + SPAB (Static Pairwise Attention Bias) |
| Parametros totales | 11.297.555 (2.908.947 entrenables + 8.388.608 congelados en SPAB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en float32 segun model card; no se documentan GGUF ni otras) |
| Idiomas soportados | Ingles |
| Licencia | Pesos: CC BY-NC-SA 4.0; codigo: MIT |
| Formato de pesos | Safetensors (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 9 capas con `d_model` de 144, 3 cabezas de atencion (dimension 48 por cabeza) y 1 KV head, es decir, multi-query attention. El FFN tiene tamano intermedio de 432. La pieza diferencial es SPAB: para cada par query-key, el modelo hace un hash de los dos IDs de token en una tabla de 8.388.608 entradas en float32, extrae el valor PMI de ese par, lo multiplica por una escala aprendida por cabeza y lo suma a los logits de atencion antes del softmax. El sesgo ignora la posicion y depende solo de que tokens intervienen, de modo que el modelo arranca el entrenamiento con un prior de co-ocurrencia y solo tiene que aprender cuanto confiar en el.

El entrenamiento usa 12B tokens con una mezcla curada: FineWeb-Edu (43,1%), Cosmopedia (24,3%), OpenMathInstruct-2 (13,5%), Tiny Strange Textbooks (9,0%), MegaScience de medicina y biologia de curacion propia (5,0%), High-Quality English Sentences (3,0%), ScienceQA (1,2%) y Orca-Math Word Problems 200k (0,9%). Todos los datos se tokenizaron con el BPE de 5.048 tokens del modelo y se reservo un 1% para validacion. La model card no documenta fases de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva basica en ingles, con decodificacion greedy o por muestreo.
- Razonamiento aritmetico elemental: el benchmark Arithmark-3 reporta 41,70%, el mejor resultado relativo del modelo entre las tareas evaluadas.
- Resolucion de problemas matematicos de nivel basico, favorecida por la presencia de OpenMathInstruct-2 y Orca-Math en el corpus.
- Preguntas de ciencia de nivel escolar, por la mezcla de ScienceQA, MegaScience y Tiny Strange Textbooks.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo ingles.
- Capacidades especiales: no dispone de modo thinking, vision ni audio. La unica particularidad es el sesgo SPAB en la atencion.

## Casos de uso

- Investigacion sobre sesgos inductivos en atencion: sirve para replicar y analizar el efecto de inyectar PMI en los logits de atencion frente a un transformer equivalente sin SPAB, midiendo la diferencia en convergencia y perplejidad.
- Docencia y divulgacion de arquitecturas transformer: con 9 capas y `d_model` de 144, el modelo es lo bastante pequeno para inspeccionar pesos, mapas de atencion y la tabla SPAB en un cuaderno sin GPU dedicada.
- Pruebas de infraestructura de despliegue: util para validar pipelines con `trust_remote_code`, carga en Transformers y servidores de inferencia ligeros antes de pasar a modelos mayores.
- Generacion de texto controlada en entornos de test: su tamano permite ejecutarlo en CPU y usarlo como generador de relleno en pruebas de integracion de aplicaciones que consumen un endpoint de texto.
- Estudio de la tabla PMI: la tabla congelada de 8,39M entradas puede analizarse como recurso linguistico para examinar asociaciones entre tokens en el corpus de entrenamiento.
- Experimentos de destilacion o inicializacion: el checkpoint puede servir como punto de partida para estudiar tecnicas de transferencia en modelos de menos de 5M parametros entrenables.

## Benchmarks y rendimiento

Resultados publicados en la model card, todos 0-shot `acc_norm` con la metodologia de Open SLM Leaderboard:

| Benchmark | Resultado |
|---|---|
| HellaSwag | 27,22% |
| ARC-Easy | 34,68% |
| ARC-Challenge | 24,49% |
| PIQA | 54,95% |
| Arithmark-3 | 41,70% |

La model card incluye ademas una tabla comparativa comentada en el HTML (no visible en el render) frente a Ember-2, BananaMind-2-Micro y GPT-S-1.4M. Segun esos datos, Tokle-SPAB-3M supera a los tres en ARC-Easy, ARC-Challenge y Arithmark-3, queda por detras de BananaMind-2-Micro en HellaSwag (28,27% frente a 27,22%) y de GPT-S-1.4M en PIQA (55,17% frente a 54,95%). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. Los pesos entrenables en float32 ocupan unos 12 MB y la tabla SPAB unos 32 MB, mas el overhead de activaciones para 512 tokens.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GTX 1650 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer de los ultimos diez anos, y tambien en CPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la via documentada. No se ha verificado compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada hace probable que no funcionen sin portar el codigo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano, se espera latencia de milisegundos en GPU y decenas de milisegundos por token en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

Datos tomados de la tabla comparativa incluida en la model card (0-shot `acc_norm`, Open SLM Leaderboard):

| Modelo | Parametros | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | Arithmark-3 | Licencia |
|---|---|---|---|---|---|---|---|
| Tokle-SPAB-3M (Tech.us) | 2,9M entrenables + 8,39M congelados | 27,22% | 34,68% | 24,49% | 54,95% | 41,70% | CC BY-NC-SA 4.0 |
| Ember-2 (SurjoLabs) | 2,96M x2 | 27,28% | 33,42% | 22,01% | 55,11% | 35,90% | No disponible |
| BananaMind-2-Micro (BananaMind) | 2,9M | 28,27% | 33,12% | 21,93% | 53,21% | 34,00% | No disponible |
| GPT-S-1.4M (Axiomic Labs) | 1,4M | 26,89% | 31,57% | 21,93% | 55,17% | 30,20% | No disponible |

La ventaja mas clara de Tokle-SPAB-3M se concentra en Arithmark-3 y ARC-Challenge; en el resto las diferencias son de uno o dos puntos porcentuales. La licencia no comercial es una desventaja frente a alternativas con licencias permisivas, si bien no se dispone de informacion sobre las licencias de los modelos comparados.

## Limitaciones y advertencias

- Modelo diminuto: con unos 2,9M parametros entrenables y estados ocultos de 144 dimensiones, las generaciones son a menudo repetitivas, incoherentes o factualmente incorrectas. El autor lo describe explicitamente como artefacto de investigacion, no como asistente.
- Contexto muy corto: 512 tokens como maximo, y las tablas RoPE no se construyen mas alla de esa longitud.
- Solo ingles: entrenado con texto web, educativo, sintetico y matematico en ingles.
- Sin ajuste por instrucciones ni alineacion de seguridad: puede reproducir sesgos presentes en los datos web y no dispone de filtros de contenido.
- Licencia no comercial: los pesos estan bajo CC BY-NC-SA 4.0, con atribucion obligatoria y obligacion de compartir derivados bajo la misma licencia. No es apto para uso comercial.
- Dependencia de `trust_remote_code`: la carga ejecuta codigo del repositorio, lo que exige auditar el codigo antes de usarlo en entornos controlados.
- Riesgo de alucinacion: muy alto por la escala del modelo y la ausencia de alineacion.
- Compatibilidad limitada con herramientas de inferencia estandar: al ser una arquitectura personalizada, es probable que no funcione directamente con vLLM, llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/techdotus/Tokle-SPAB-3M
- Paper o blog tecnico: no disponible
- Repositorio de codigo: no disponible (el codigo de modelado se distribuye dentro del repositorio de Hugging Face bajo licencia MIT)
- Demo: no disponible
- Open SLM Leaderboard (metodologia de evaluacion citada): no disponible en la informacion proporcionada
