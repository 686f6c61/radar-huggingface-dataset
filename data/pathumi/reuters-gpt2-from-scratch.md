# Pathumi/reuters-gpt2-from-scratch

## Resumen

Pathumi/reuters-gpt2-from-scratch es un modelo de lenguaje autoregresivo basado en la arquitectura GPT-2, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre un corpus de articulos de la agencia Reuters. Lo desarrolla el usuario Pathumi, aparentemente en el contexto del curso o proyecto Ingenium Academy, y su proposito es eminentemente educativo: ilustrar el flujo completo de entrenamiento autosupervisado con Causal Language Modeling usando Hugging Face Transformers y PyTorch.

El modelo es deliberadamente pequeno: 16.504.320 parametros totales, 4 capas transformer, 4 cabezas de atencion y una dimension de embedding de 256. La longitud maxima de secuencia durante el entrenamiento fue de 128 tokens, lo que limita severamente su utilidad practica en produccion. El tokenizador asociado (ingeniumacademy/gpt2-reuters-tokenizer) tiene un vocabulario de 52.000 tokens, mayor que el GPT-2 estandar de 50.257.

Su relevancia actual es limitada fuera del ambito docente: sirve como referencia de como entrenar un modelo de lenguaje desde cero con recursos modestos (Google Colab con GPU y FP16), y como ejemplo de las limitaciones de un modelo de este tamano y contexto. No es un modelo competitivo frente a alternativas modernas para generacion de texto real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, autoregresivo) |
| Parametros totales | 16.504.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Capas transformer | 4 |
| Cabezas de atencion | 4 |
| Dimension de embedding | 256 |
| Vocabulario | 52.000 tokens |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica de tipo decoder-only con atencion causal, pero reducida a 4 capas, 4 cabezas y 256 dimensiones de embedding. Se inicializo con pesos aleatorios, sin reutilizar ningun checkpoint preentrenado de GPT-2, y se entreno con el objetivo de modelado de lenguaje causal (prediccion del siguiente token). El tokenizador empleado es especifico del corpus Reuters y cuenta con 52.000 tokens de vocabulario.

Los datos de entrenamiento provienen del dataset ingeniumacademy/reuters_articles, con 17.262 articulos para entrenamiento, 2.158 para validacion y 2.158 para test. Cada articulo contiene titulo y cuerpo, que se concatenan en una unica secuencia. La longitud maxima se fijo en 128 tokens para reducir el coste computacional. Se evaluaron tres configuraciones: baseline (2 epocas, learning rate 5e-4), experimento 1 (5 epocas, 5e-4) y experimento 2 (2 epocas, 2e-4), con batch size 8, semilla fija 42 y entrenamiento en GPU de Google Colab con precision mixta FP16. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales; el entrenamiento es puramente autosupervisado.

## Capacidades

- Generacion de texto autoregresiva en ingles a partir de un prompt, con estilo aproximado a noticias de agencia.
- Prediccion del siguiente token y analisis de distribuciones de probabilidad sobre el vocabulario.
- Evaluacion mediante perplejidad sobre el corpus Reuters.
- Generacion con estrategias de muestreo configurables (temperature, top-k, top-p) a traves de la API de Transformers.
- Capacidad multilingue: no, solo ingles.
- Tool calling / function calling: no soportado.
- Razonamiento multi-paso o uso como agente: no soportado de forma fiable por su tamano y contexto.
- Modo thinking, vision o audio: no disponible.
- Razonamiento matematico o generacion de codigo: no es una capacidad objetivo ni se documenta.

## Casos de uso

- Docencia sobre entrenamiento desde cero: el modelo sirve para ilustrar el pipeline completo de CLM (tokenizacion, configuracion, Trainer API, evaluacion por perplejidad) en un entorno de recursos limitados como Colab.
- Experimentacion con hiperparametros: comparar configuraciones de epocas y learning rate (como los tres experimentos documentados) y medir su impacto en la perplejidad de validacion.
- Generacion de texto sintetico con estilo periodistico para pruebas de sistemas downstream, aceptando que la calidad sera baja y el contexto de 128 tokens muy limitado.
- Analisis de distribuciones de probabilidad del siguiente token en tareas de investigacion linguistica o de interpretabilidad a pequena escala.
- Pruebas de integracion con text-generation-inference y endpoints compatibles, ya que el repo declara compatibilidad con esos tags, para validar pipelines de despliegue con modelos minimos.
- Referencia negativa o baseline en estudios comparativos: medir cuanto mejora un modelo moderno frente a un GPT-2 diminuto entrenado desde cero sobre el mismo corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye valores de perplejidad, MMLU, HumanEval, GSM8K ni ninguna otra metrica numerica de evaluacion, pese a mencionar que la evaluacion por perplejidad es uno de los usos previstos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (16,5 M de parametros, aproximadamente 33 MB de pesos en FP16; el repo ocupa 0,1 GB). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento original se hizo en una GPU de Google Colab.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia.
- Opciones de despliegue: transformers (carga directa con GPT2LMHeadModel), text-generation-inference (el repo declara el tag), endpoints compatibles; no se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, la latencia deberia ser de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pathumi/reuters-gpt2-from-scratch | 16,5 M | 128 | no disponible | Hugging Face | Entrenado desde cero, solo ingles, proposito educativo |
| GPT-2 small (OpenAI) | 124 M | 1.024 | MIT | Hugging Face | Preentrenado en corpus amplio, mucho mas capable pese a ser pequeno |
| GPT-2 medium (OpenAI) | 355 M | 1.024 | MIT | Hugging Face | Mayor calidad de generacion, mismo contexto superior |
| DistilGPT-2 | 82 M | 1.024 | Apache 2.0 | Hugging Face | Destilado de GPT-2, buen equilibrio tamano/calidad |

La comparacion es desigual por diseno: el modelo de Pathumi es aproximadamente 7,5 veces mas pequeno que GPT-2 small y su contexto es 8 veces menor. No se dispone de benchmarks propios para comparar calidad de forma objetiva.

## Limitaciones y advertencias

- Tamano muy reducido (16,5 M de parametros) y solo 4 capas: la coherencia y calidad del texto generado sera baja, con alta probabilidad de repeticiones y divagaciones.
- Contexto de solo 128 tokens: insuficiente para conversaciones multi-turno, documentos largos o cualquier tarea que requiera memoria extendida.
- Entrenado unicamente en ingles y sobre un corpus especifico (Reuters), por lo que el estilo y el vocabulario estaran sesgados hacia el registro periodistico de agencia.
- Riesgo elevado de alucinacion: al ser un modelo pequeno entrenado desde cero, generara afirmaciones plausibles pero falsas con facilidad; no debe usarse como fuente de informacion.
- Sesgos del corpus Reuters (perspectiva editorial, cobertura geografica y tematica concreta) se reflejaran en las salidas.
- Licencia no disponible: no se puede confirmar el uso comercial; se recomienda tratar el modelo como no apto para produccion hasta que el autor aclare la licencia.
- Sin alineacion (RLHF/DPO) ni filtros de seguridad documentados: puede generar contenido inapropiado si se le induce.
- Fecha de creacion indicada como 2026-11-25, lo que resulta anomala; conviene verificar la procedencia y vigencia del repositorio.
- No hay variantes cuantizadas publicadas ni resultados de benchmarks que permitan evaluar su calidad de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pathumi/reuters-gpt2-from-scratch
- Dataset de entrenamiento: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
- Perfil del autor: https://huggingface.co/Pathumi
