# zk19604/promptguard

## Resumen

PromptGuard es un clasificador binario de inyección de prompts desarrollado por el usuario zk19604 y publicado en Hugging Face. No es un modelo de lenguaje: es un pipeline clásico de scikit-learn que combina vectorización TF-IDF con una máquina de vectores de soporte (SVM) lineal, empaquetado con MLflow en formato skops. Su función es etiquetar un texto como `injection` o `safe` antes de que llegue al modelo generativo, actuando como filtro de seguridad de baja latencia.

El problema que aborda es el de la inyección de prompts, una de las vulnerabilidades más extendidas en aplicaciones con LLM, donde un atacante introduce instrucciones que secuestran el comportamiento del sistema. La propuesta del autor es deliberadamente ligera: ejecución en CPU en milisegundos, sin GPU ni dependencias de deep learning, lo que facilita su despliegue como primera capa de defensa en pipelines existentes.

La relevancia de esta ficha reside en su honestidad metodológica: el autor publica resultados en un conjunto de test sintético casi perfectos (F1 cercano a 0,99) junto con una evaluación externa en datos humanos reales donde el recall cae drásticamente al 30,6 % en inglés y al 7,9 % en otros idiomas. Esa brecha entre rendimiento sintético y real es el dato clave para cualquier evaluación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TF-IDF + SVM lineal (clasificador binario) |
| Parametros totales | No disponible (modelo lineal disperso; no se publica recuento de características ni coeficientes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TF-IDF sobre el texto completo; sin ventana definida) |
| Tipos de cuantizacion | No aplica (no hay pesos neuronales; serialización skops) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.skops` y `MLmodel` (MLflow, formato skops) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal clásico, no una red neuronal. La entrada pasa por un vectorizador TF-IDF y la decisión la toma una SVM lineal; el score devuelto es el margen de la función de decisión, no una probabilidad calibrada. El umbral de decisión se almacena en `detector.json` y se eligió para capturar el 99 % de las inyecciones usando scores out-of-fold de validación cruzada de 5 pliegues sobre train+validación, dejando el test intacto para la evaluación final.

El entrenamiento se realizó sobre el dataset `xTRam1/safe-guard-prompt-injection`, con 10.133 filas tras limpieza y un split 70/15/15 con semilla 42. El autor seleccionó el modelo entre 10 candidatos según F1 de validación. Una innovación destacable es la capa de saneamiento previa (`sanitize.py`): normalización Unicode, eliminación de caracteres invisibles, mapeo de caracteres homóglifos y decodificación de fragmentos en Base64. El detector evalúa el texto original y sus variantes decodificadas y se queda con el score máximo, de modo que un atacante no puede ocultar una inyección simplemente codificándola.

## Capacidades

- Clasificación binaria de texto: etiqueta `injection` o `safe` con un score de margen SVM.
- Detección de inyecciones ofuscadas mediante Base64, caracteres invisibles u homóglifos, gracias a la capa de saneamiento.
- Modo sin preprocesado (`detect(texts, preprocess=False)`) para puntuar el texto crudo.
- Inferencia en CPU con latencia de milisegundos, sin GPU.
- Integración como API Python (`detect()`) y como CLI (`python predict.py "texto"`).
- Despliegue vía `snapshot_download` de `huggingface_hub`, con `requirements.txt` incluido.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Filtro de entrada en un chatbot: cada mensaje del usuario se pasa por `detect()` antes de llegar al LLM; si se etiqueta como `injection`, se bloquea o se deriva a revisión. Adecuado por su latencia de milisegundos en CPU.
- Guardarraíl en pipelines RAG: interceptar documentos o consultas recuperadas que contengan instrucciones maliciosas antes de insertarlas en el contexto del modelo generativo.
- Moderación de contenido generado por usuarios en foros o comentarios: clasificar masivamente textos en lote con TF-IDF + SVM es barato y escalable horizontalmente.
- Capa de defensa en profundidad: combinarlo con un detector neuronal como `protectai/deberta-v3-base-prompt-injection-v2` y usar PromptGuard como primer filtro rápido y barato, reservando el modelo pesado para los casos dudosos.
- Telemetría de seguridad: registrar los scores de margen SVM para monitorizar intentos de inyección y ajustar el umbral según la tasa de falsos positivos observada.
- Entornos con restricciones de hardware: despliegue en contenedores sin GPU, dispositivos edge o funciones serverless donde cargar un transformer sería inviable por memoria o coste.
- Pruebas de regresión en CI: ejecutar el CLI contra un corpus de prompts conocidos para detectar degradaciones del filtro tras cambios en el pipeline.

## Benchmarks y rendimiento

| Dataset | Accuracy | Precision | Recall | FPR | ROC-AUC |
|---|---|---|---|---|---|
| safe-guard test (1.520) | 0,994 | 0,985 | 0,996 | 0,007 | 1,000 |
| deepset/prompt-injections, inglés (421) | 0,734 | 0,941 | 0,306 | 0,011 | 0,844 |
| deepset/prompt-injections, no inglés (235) | 0,604 | 1,000 | 0,079 | 0,000 | 0,735 |

El contraste es determinante: sobre el test sintético el modelo es casi perfecto, pero sobre prompts humanos reales de deepset (nunca usados en entrenamiento) el recall en inglés cae al 30,6 % y en otros idiomas al 7,9 %. La precision alta con recall bajo indica que cuando marca `injection` acierta, pero deja pasar la mayoría de ataques reales.

## Requisitos de hardware

- VRAM: 0 GB; el modelo se ejecuta íntegramente en CPU.
- GPU: no necesaria; cualquier CPU moderna sirve.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y dispositivos edge.
- Despliegue: Python 3.11+ (probado en 3.14) con scikit-learn, MLflow y skops; instalación vía `snapshot_download` y `requirements.txt`. No requiere vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: milisegundos por lote en CPU según el autor; no se publican cifras de throughput concretas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | Recall en datos reales | Licencia |
|---|---|---|---|---|---|
| zk19604/promptguard | TF-IDF + SVM | No disponible (lineal) | Inglés | 30,6 % (deepset EN) | Apache 2.0 |
| protectai/deberta-v3-base-prompt-injection-v2 | Transformer encoder | ~184 M (DeBERTa-v3-base) | Multilingüe según model card | No disponible en esta información | No disponible en esta información |
| Modelos generativos con filtro integrado (p. ej. Llama Guard) | LLM clasificador | Miles de millones | Multilingüe | No disponible en esta información | No disponible en esta información |

El propio autor recomienda `protectai/deberta-v3-base-prompt-injection-v2` para obtener mejor recall en el mundo real. La ventaja de PromptGuard frente a alternativas neuronales es el coste de inferencia y el despliegue sin GPU; su desventaja es la cobertura limitada ante paráfrasis y ataques reales.

## Limitaciones y advertencias

- Brecha severa entre rendimiento sintético y real: solo captura ~31 % de inyecciones humanas en inglés según el propio autor.
- Solo inglés: recall del 4-8 % en prompts no ingleses.
- Débil frente a paráfrasis, ataques embebidos en textos largos y leetspeak.
- El score es un margen SVM, no una probabilidad; no debe interpretarse como confianza calibrada.
- No debe usarse como única capa de defensa; el autor lo indica explícitamente.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin validación independiente de terceros.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías ni auditoría de seguridad publicada.
- Dependencia de Python 3.11+ y de la cadena scikit-learn/MLflow/skops, lo que añade superficie de mantenimiento frente a un simple archivo de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zk19604/promptguard
- Dataset de entrenamiento: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
- Dataset de evaluación externa: https://huggingface.co/datasets/deepset/prompt-injections
- Alternativa recomendada por el autor: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
