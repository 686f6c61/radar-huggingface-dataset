# orqan137/Kanana-ORQAN137-Privacy-Span-3B-v1

## Resumen

Kanana-ORQAN137-Privacy-Span-3B-v1 es un modelo de etiquetado de tokens (token classification) para deteccion y enmascarado de nombres de personas en texto coreano, desarrollado por el usuario orqan137 como parte de la serie OR137 Guard. Se construye sobre el backbone de texto kakaocorp/kanana-2-3b-instruct mediante un adaptador LoRA de rango 16 y una cabeza BIO de 13 etiquetas, con atencion bidireccional explicita para que cada caracter aproveche contexto a izquierda y derecha.

El modelo resuelve un problema concreto de privacidad: localizar nombres propios en coreano y devolver sus offsets de caracteres para poder enmascararlos antes de indexar, almacenar o compartir documentos. Ademas, incorpora reglas separadas para direcciones de correo, telefonos coreanos y cadenas que se parecen a numeros de registro residente con fechas validas. La evaluacion reportada sobre 4.999 frases de KLUE NER arroja una F1 de persona del 93,40% y una tasa de falsas alarmas en frases sin nombres del 1,33%.

Es relevante porque aborda una tarea de PII en un idioma con poca cobertura de herramientas especificas (coreano) y lo hace con un modelo de 3B parametros que puede ejecutarse en CPU, aunque su tamano lo hace mas pesado que las alternativas basadas en encoders compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (backbone Kanana 2 3B) con adaptador LoRA r=16 y cabeza BIO de 13 etiquetas; atencion bidireccional explicita |
| Parametros totales | 3.207.670.797 (incluyendo adaptador y cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea BF16 en evaluacion; se menciona ejecucion en CPU) |
| Idiomas soportados | coreano (ko) |
| Licencia | kanana-open-license (licencia del modelo base aplicable; conservar LICENSE y NOTICE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone de texto kakaocorp/kanana-2-3b-instruct y le aplica un LoRA de rango 16 junto con una cabeza de clasificacion BIO de 13 etiquetas. La adaptacion introduce atencion bidireccional explicita, de modo que cada caracter puede atender tanto al contexto izquierdo como al derecho, algo necesario para delimitar spans de nombres. El autor aclara que se trata de una adaptacion local del backbone instruct y no de un sistema nativo de decision de politicas de privacidad.

El entrenamiento principal uso 19.001 frases durante 2 epocas, con 1.188 pasos de optimizador y 27.034.125 parametros actualizados. La seleccion de checkpoint se hizo unicamente sobre 2.000 frases de desarrollo, eligiendo la epoca 2. Existe un adaptador adicional opcional denominado `office`, entrenado con KLUE NER (1.800 frases) y townboy/korean-pii-dataset (3.000 frases), con LoRA en capas 22-31, r=16, learning rate 3e-5, umbral 0,64 y semilla 613, orientado a spans de nombres en documentos de estilo administrativo. No se reportan datos sobre RLHF, DPO ni composicion detallada del dataset de entrenamiento principal mas alla de KLUE.

## Capacidades

- Deteccion y enmascarado de nombres de personas en texto coreano, devolviendo offsets de caracteres.
- Clasificacion de spans mediante etiquetado BIO de 13 etiquetas.
- Reglas separadas para direcciones de correo electronico, telefonos coreanos y cadenas similares a numeros de registro residente con fechas validas.
- Umbral configurable de persona (`--person-threshold`, valor sugerido 0,87) para reducir falsas alarmas a costa de perder nombres.
- Adaptador opcional `office` para nombres en documentos sinteticos de estilo administrativo.
- Inferencia local en CPU sobre Linux x86-64 con Python 3.12, cargando safetensors locales sin codigo remoto personalizado ni peticiones de red con el texto del documento.
- No dispone de generacion de texto libre, razonamiento conversacional, tool calling ni capacidades multimodales: es un modelo de token classification.

## Casos de uso

- Enmascarado previo a indexacion en buscadores: el modelo localiza nombres en solicitudes de clientes y devuelve offsets para sustituirlos antes de construir indices, reduciendo exposicion de PII en el corpus.
- Anonimizacion de documentos administrativos: con el adaptador `office`, se aplica a textos de estilo documental donde la F1 de span PERSON sube de 85,97 a 90,67 en K-PII-Bench (test_track_a, n=1.024).
- Cumplimiento de privacidad en pipelines de datos: se integra como paso previo de preprocesado para redactar nombres, correos y telefonos antes de almacenar o entrenar con datos de usuarios.
- Redaccion de registros de atencion al cliente: permite procesar transcripciones o tickets en coreano y enmascarar identificadores personales antes de archivarlos o compartirlos con terceros.
- Revision humana asistida: el wrapper devuelve texto enmascarado y offsets, de modo que un revisor puede comprobar nombres no detectados antes de publicar el resultado.
- Filtrado de conjuntos de datos para investigacion: util para detectar y eliminar PII de corpus coreanos antes de liberarlos o usarlos en experimentos.
- Deteccion de datos sensibles en formularios: las reglas de telefono, correo y numeros tipo registro residente permiten marcar campos sensibles en entradas de usuario.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de nombres (por defecto) | 93,55% |
| Recall de nombres (por defecto) | 93,25% |
| F1 de persona (por defecto) | 93,40% |
| Falsas alarmas en frases sin nombres | 1,33% |
| Evaluacion | 4.999 frases de KLUE NER previamente observadas, coincidencia estricta de span sobre caracteres originales |

Adaptador `office` frente al modelo por defecto en K-PII-Bench (test_track_a, PERSON, n=1.024):

| Metrica | Default | office |
|---|---:|---:|
| F1 de span de persona (%) | 85,97 | 90,67 |
| Falsos positivos | 274 | 137 |
| Nombres no detectados | 162 | 142 |
| Documentos con todos los spans de nombre correctos | 749 | 850 |

El autor indica que el adaptador `office` reduce la F1 general de nombres en KLUE de 93,27 a 93,13 sobre 4.999 frases, por lo que el modelo por defecto se mantiene sin cambios. Un bootstrap pareado sobre 49 plantillas dio un intervalo del 95% de +2,66 a +7,00 puntos para el cambio de F1 en documentos sinteticos. Las puntuaciones se obtuvieron con inferencia BF16; los resultados en CPU local pueden variar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.207.670.797 parametros, en BF16 rondaria los 6,4 GB solo de pesos, mas overhead de activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado; por tamano seria viable en GPUs con 8 GB o mas en BF16, pero el autor no lo documenta.
- Despliegue: el autor proporciona un wrapper propio (`kanana_privacy.py`) con requisitos fijados (`requirements-cpu-lock.txt`) para Linux x86-64 y Python 3.12; se ejecuta en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: se requiere descargar por separado el modelo base kakaocorp/kanana-2-3b-instruct en una revision fijada; el pipeline generico de token-classification no reproduce la codificacion por caracteres ni la adaptacion de atencion.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El autor senala unicamente que el modelo cargado es mas pesado que las lineas base de encoders compactos, sin ofrecer nombres ni metricas de esos modelos.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado solo para coreano; no hay soporte documentado para otros idiomas.
- La evaluacion principal se realizo sobre 4.999 frases de KLUE NER previamente observadas, lo que limita la generalizacion a dominios distintos.
- El adaptador `office` se evaluo en documentos sinteticos que comparten plantillas con evaluaciones anteriores, por lo que los resultados pueden no trasladarse a documentos reales.
- Riesgo de falsos negativos: el autor recomienda revisar la salida en busca de nombres no detectados antes de compartirla, y advierte que subir el umbral a 0,87 puede perder mas nombres.
- Riesgo de falsos positivos: aunque la tasa en frases sin nombres es del 1,33%, existen falsas alarmas documentadas (274 en el conjunto de K-PII-Bench para el modelo por defecto).
- No es un sistema de decision de politicas de privacidad: es una adaptacion local del backbone instruct, no Kanana Decide nativo.
- Restricciones de licencia: aplica la kanana-open-license del modelo base; es obligatorio conservar LICENSE y NOTICE, y revisar los terminos antes de uso comercial.
- El pipeline generico de token-classification de transformers no funciona correctamente con este modelo; es necesario usar el wrapper suministrado.
- Requiere descargar y fijar una revision concreta del modelo base; desplegar sin fijar revisiones introduce riesgo de reproducibilidad.
- El autor indica que la inferencia no realiza peticiones de red con el texto del documento, pero el entorno de ejecucion debe revisarse antes de usarlo con datos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-ORQAN137-Privacy-Span-3B-v1
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Perfil del autor: https://huggingface.co/orqan137
- G01 AgentGuard: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B
- G02 URLGate: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M
- README en coreano: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B/blob/main/README_KO.md
- Dataset KLUE: https://huggingface.co/datasets/klue/klue
- Dataset townboy/korean-pii-dataset: https://huggingface.co/datasets/townboy/korean-pii-dataset
- Dataset K-PII-Bench: https://huggingface.co/datasets/woohyun212/k-pii-bench
