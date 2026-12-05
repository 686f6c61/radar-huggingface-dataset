# Yashhh999/gradientTrace

## Resumen

gradientTrace es un detector binario de texto generado por IA construido sobre el backbone `microsoft/deberta-v3-large` (434 millones de parametros). Lo desarrolla el usuario Yashhh999 y se publica en Hugging Face bajo la libreria transformers con pipeline `text-classification`. El modelo estima la probabilidad de que un fragmento de texto (hasta 512 tokens) haya sido producido por una maquina, devolviendo una puntuacion que se compara con un umbral de corte calibrado.

El problema que aborda es el de la deteccion de contenido sintetico en contextos de integridad academica, moderacion y verificacion editorial. Su enfoque combina un encoder transformer preentrenado con aumentacion de datos mediante "texto humanizado" y particiones disjuntas por generador, de modo que el conjunto de evaluacion excluye los modelos usados en entrenamiento. Esta decision metodologica es relevante porque ataca uno de los fallos clasicos de los detectores: la sobreajuste a un generador concreto.

La version desplegada y recomendada es `gradientTrace-v2-pilot`, que anade una fusion estilometrica (`fusions/stylo-ext`). El repositorio actual conserva la "puerta externa congelada" (`external_gate_v1.jsonl`, 1.600 filas) y los informes de evaluacion. El modelo base v1 mantiene su tabla de evaluacion historica, aunque el autor pide citar las cifras de la puerta externa. No se declaran licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large) para clasificacion de secuencias |
| Parametros totales | 434.013.185 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-v3-large |
| Tarea | Clasificacion binaria texto humano / texto IA |
| Tamano del repositorio | 96,7 GB |
| Libreria | transformers |
| Precision de entrenamiento | fp16 |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-large afinado para clasificacion binaria. DeBERTa-v3 introduce atencion desenredada (disentangled attention) y un mecanismo de embedding de posiciones relativas, lo que le permite modelar dependencias locales y globales con 434 millones de parametros. La cabeza de clasificacion produce una unica logit que, tras sigmoide, se interpreta como P(texto generado por maquina).

El entrenamiento se realizo en una Tesla T4 en fp16 con batch efectivo de 64. La receta incluye pares prompt-texto con texto humano y texto de modelo, aumentacion con texto humanizado y particiones disjuntas por generador (el generador de evaluacion, Qwen2.5-3B-Instruct, queda fuera del entrenamiento). La version v2 anade una fusion estilometrica externa (`fusions/stylo-ext`) que combina la salida del clasificador con rasgos estilometricos. El autor no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Deteccion binaria de texto generado por IA en fragmentos de hasta 512 tokens.
- Salida de probabilidad calibrada que se compara con un umbral de corte desplegado (0,88096, es decir, 88,10%).
- Evaluacion por pares sobre el mismo prompt: AUROC por pares de 0,9600 (90,60% de acierto).
- Robustez frente a generadores no vistos en entrenamiento (Qwen2.5-3B-Instruct como generador retenido).
- Fusion con senales estilometricas en la version v2 (`stylo-ext`).
- Interfaz web de porcentaje mediante `python web/server.py` en el repositorio GitHub.
- Compatibilidad con text-embeddings-inference y endpoints segun los tags del repositorio.
- No soporta tool calling, agentes, vision ni audio: es un clasificador de texto, no un modelo generativo.

## Casos de uso

- Verificacion de integridad academica: el modelo puntua entregas de alumnos y devuelve una probabilidad que el revisor compara con el umbral del 88,10%; debe usarse como evidencia adicional, nunca como prueba unica.
- Moderacion de contenido en plataformas: filtrado previo de publicaciones sospechosas de ser generadas masivamente, con el clasificador actuando como primera capa antes de revision humana.
- Auditoria editorial: deteccion de articulos o resenas producidos por modelos en medios y marketplaces, aprovechando la evaluacion especifica sobre los dominios de noticias y resenas.
- Control de calidad en pipelines de datos: marcado de texto sintetico en corpus de entrenamiento para evitar contaminacion de datasets propios.
- Investigacion sobre deteccion: banco de pruebas reproducible con la puerta externa congelada (`external_gate_v1.jsonl`) para comparar detectores bajo condiciones controladas.
- Verificacion de resenas de producto: la porcion de resenas del gate muestra AUROC de 0,9498 con FPR del 0,50% al corte, adecuada para senalizar resenas sospechosas en comercio electronico.
- Monitorizacion de foros y comunidades: deteccion de cuentas que publican texto sintetico de forma sistematica, agregando puntuaciones por usuario.

## Benchmarks y rendimiento

Puerta externa congelada (v2-pilot con fusion estilometrica), corte desplegado 0,88096:

| Particion | n humano / n IA | AUROC | TPR al corte | FPR al corte |
|---|---|---|---|---|
| news | 400 / 400 | 0,9491 | 84,00% | 1,50% |
| reviews | 400 / 400 | 0,9498 | 32,00% | 0,50% |
| pooled | 800 / 800 | 0,9421 | 58,00% | 1,00% |

Datos adicionales: AUROC por pares sobre el mismo prompt de 0,9600 (90,60% de acierto); TPR@1%FPR agrupado de 0,5850 en local y 0,5863 en la repeticion de Kaggle del 2026-12-03.

Evaluacion retenida del modelo v1 (historica):

| Particion | n | AUROC | TPR @ 1% FPR |
|---|---|---|---|
| val | 15.216 | 1,0000 | 0,999 |
| test_indomain | 15.181 | 0,9999 | 1,000 |
| test_ood_generators | 16.000 | 1,0000 | 1,000 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1 GB para los 434 millones de parametros, mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: Tesla T4 (la usada en entrenamiento), RTX 3060/4060 en adelante; A100 o H100 no son necesarias para inferencia.
- Cabe en GPU consumer: si, incluidas GTX 1660, RTX 2060 y superiores.
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints compatibles; cuantizacion a int8 o fp16 para reducir memoria.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gradientTrace (v2-pilot) | 434 M | 512 | DeBERTa-v3-large + fusion estilometrica | no disponible | Hugging Face + GitHub |
| Detectores basados en RoBERTa-large | ~355 M | 512 | Encoder afinado para deteccion | variable | Hugging Face |
| DetectGPT y variantes | no aplica (metodo) | variable | Perturbacion y comparacion de log-probabilidades | variable | Repositorios de investigacion |

No se dispone de resultados de benchmarks comparativos directos con estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Falsos positivos en escritura humana atipica: el propio autor advierte que las puntuaciones son evidencia, no prueba.
- Texto de IA en registro plano puede pasar desapercibido.
- El modo de fallo conocido es el texto parafraseado o humanizado: la aumentacion con texto humanizado ayuda, pero no elimina el problema.
- No debe usarse como base unica para decisiones de integridad academica o moderacion.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Idiomas no declarados: la evaluacion publicada se centra en ingles (noticias y resenas), por lo que el rendimiento en castellano es desconocido.
- Ventana de 512 tokens: los documentos largos deben trocearse, lo que puede diluir la senal.
- Repositorio de 96,7 GB: la descarga completa es costosa; conviene descargar solo los pesos necesarios.
- La tabla de evaluacion v1 con AUROC cercano a 1,0 corresponde a particiones internas y no debe citarse como rendimiento real; el autor pide usar las cifras de la puerta externa.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el de sobreconfianza en la puntuacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yashhh999/gradientTrace
- Version recomendada v2-pilot: https://huggingface.co/Yashhh999/gradientTrace-v2-pilot
- Repositorio GitHub: https://github.com/Yashhh999/gradientTrace
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
