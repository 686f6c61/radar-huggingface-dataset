# tysirai/FLAIR-RFMiD-Risk

## Resumen
FLAIR-RFMiD-Risk es un modelo de clasificacion multiclase para imagenes de fondo de ojo (retinografia) publicado por TysirAI bajo el identificador `tysirai/FLAIR-RFMiD-Risk`. No es un modelo entrenado desde cero: es un `rebuild` que reutiliza como codificador congelado el backbone de FLAIR (Foundation Language-Image Model of the Retina, Silva-Rodriguez et al., Medical Image Analysis 2025) y le anade una cabeza lineal de regresion logistica para estimar el riesgo de enfermedad en la cohorte RFMiD (normal frente a anormal).

La receta es un probe lineal sobre caracteristicas estandarizadas (la estandarizacion queda plegada dentro de la cabeza), con regularizacion C = 1e-05 elegida por AUROC en el split de validacion oficial, entrenada sobre las 1.920 imagenes del split de entrenamiento de RFMiD. El repo ocupa 0,1 GB y la version v2 no duplica los pesos del codificador: descarga el `model.safetensors` original de Hugging Face en el primer uso y almacena solo los tensores adicionales de la cabeza en `head.safetensors`.

Es relevante ahora porque ilustra el patron de reutilizacion de encoders fundacionales medicos con cabezas ligeras y bajo coste de computo, pero tambien por sus advertencias explicitas de fuga de datos: el codificador se preentreno con imagenes de RFMiD, incluido el split de test, por lo que las metricas publicadas estan sobreestimadas respecto a un modelo que nunca vio esas imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FLAIR congelado (backbone de imagen) mas cabeza lineal de regresion logistica multiclase sobre caracteristicas estandarizadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: varios segun el paper FLAIR, CC-BY-4.0 para RFMiD |
| Formato de pesos | safetensors (`model.safetensors` heredado del repo original y `head.safetensors` para la cabeza) |

Interfaz declarada (`library_name: tysirai`):

| Slot | Nombre | Tipo |
|---|---|---|
| Entrada | `images` | `image` |
| Salida | `cls:logits` | `Tensor(B, C)` |
| Salida | `cls:probs` | `Tensor(B, C)` (opcional) |
| Salida | `cls:label` | `Tensor(B) int64` (opcional) |

## Arquitectura y entrenamiento
El modelo sigue un esquema de evaluacion lineal (linear probing): el encoder FLAIR se mantiene congelado y sobre sus caracteristicas se ajusta una regresion logistica multiclase implementada con scikit-learn, con normalizacion de caracteristicas plegada dentro de la cabeza. El ajuste se hizo con C = 1e-05 y la seleccion de hiperparametro se realizo maximizando AUROC sobre el split de validacion oficial de RFMiD.

Los datos de entrenamiento de la cabeza son las 1.920 imagenes del split oficial de entrenamiento de RFMiD. El encoder, en cambio, procede de los pesos originales de FLAIR (Apache-2.0), preentrenados por sus autores con los datasets publicos de fondo de ojo del paper FLAIR, ademas de `tysirai/RFMiD-Cls@v1` e `tysirai/IDRiD-Cls@v1` en etapas de preentrenamiento. No hay informacion sobre RLHF, DPO ni tecnicas de alineacion, que no resultan aplicables a un clasificador de imagen.

Un detalle tecnico relevante es la gestion de ficheros en v2: el `model.safetensors` se descarga en el primer uso del mismo fichero del repositorio original (mismo SHA-256) y solo los tensores no presentes en el original se guardan en `head.safetensors`. El conjunto de fidelidad declara tolerancias de `atol = 0,01` para `cls:logits` y `atol = 0,001` para `cls:probs`, con `rtol = 0` en ambos casos.

## Capacidades
- Clasificacion multiclase de imagenes de fondo de ojo para evaluacion de riesgo de enfermedad en el marco de RFMiD (normal frente a anormal y categorias derivadas del protocolo).
- Salida de logits, probabilidades y etiqueta predicha a partir de un lote de imagenes (`images` de tipo `image`).
- Inferencia por lotes: las salidas son tensores con dimension de batch `B`.
- Integracion mediante la libreria `tysirai` (`tysirai.load("hf://tysirai/FLAIR-RFMiD-Risk@v2")`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de imagen, no un modelo generativo de texto.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No se declaran capacidades multilingues porque no procesa texto.

## Casos de uso
- Triage en cribado de retinopatia: el modelo puntua retinografias y las ordena por probabilidad de anomalia, lo que permite priorizar la revision por oftalmologos en programas de cribado masivo. Es adecuado porque la salida `cls:probs` es directamente utilizable como score para umbralizar.
- Clasificador binario normal/anormal en pipelines de investigacion: integrado como etapa previa que descarta imagenes sin hallazgos antes de analisis mas costosos (segmentacion de vasos, lesion detection).
- Evaluacion comparativa de encoders medicos: sirve como referencia de linear probing sobre FLAIR para medir cuanto aporta un encoder frente a otro en la tarea RFMiD con un protocolo reproducible (`retina/rfmid-risk@v1`).
- Etiquetado asistido para construccion de datasets: usar las probabilidades como preetiquetas en un flujo de anotacion activa, con revision humana de los casos cercanos al umbral.
- Benchmark de reproducibilidad: el repositorio incluye conjunto de fidelidad y tolerancias, lo que permite comprobar que la implementacion `tysirai` reproduce los logits esperados en entornos de investigacion.
- Validacion de tuberias de despliegue de modelos medicos: por su licencia Apache-2.0 y su reducido tamano de repo (0,1 GB sin contar los pesos descargados en el primer uso), es util para probar servidores de inferencia y monitorizacion de metricas de clasificacion.

## Benchmarks y rendimiento
Resultados declarados en la model card para el split de test de RFMiD bajo el protocolo `retina/rfmid-risk@v1`:

| Metrica | Valor |
|---|---|
| AUROC | 0,980 (intervalo de confianza al 95 %: 0,971 a 0,988) |
| Accuracy | 0,792 |
| Balanced accuracy | 0,504 |
| Macro F1 | 0,449 |

No se han publicado en la informacion disponible resultados frente a modelos de referencia comparables. Hay que interpretar estas cifras con la advertencia de solapamiento de test que se detalla en la seccion de limitaciones: el encoder fue preentrenado con imagenes de RFMiD, incluido el split de test.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y la indicacion del autor advierte de no inferir tamano de pesos ni VRAM a partir de el. El repositorio ocupa 0,1 GB sin contar los pesos del encoder, que se descargan en el primer uso.
- GPU recomendadas: no disponibles; al ser un encoder congelado mas una cabeza logistica, la inferencia es de las mas ligeras de un modelo de vision, pero no hay datos publicados de consumo.
- Encaje en GPU consumer: no disponible de forma concreta por falta de datos de tamano de pesos.
- Opciones de despliegue: la ruta documentada es la libreria `tysirai` (requiere una release posterior a v0.1.6 para cargar v2; las versiones anteriores cargan v1). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/FLAIR-RFMiD-Risk v2 | Clasificacion multiclase en retinografia (RFMiD) | no disponible | no aplica | AUROC 0,980; accuracy 0,792; balanced accuracy 0,504; macro F1 0,449 | Apache-2.0 | Hugging Face (`tysirai/FLAIR-RFMiD-Risk`) |
| FLAIR (jusiro2/FLAIR) | Encoder fundacional de retina con supervision en lenguaje | no disponible | no aplica | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (`jusiro2/FLAIR`) |
| tysirai/RFMiD-Cls@v1 | Clasificacion sobre RFMiD | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible | Hugging Face (cita en la card del autor) |
| tysirai/IDRiD-Cls@v1 | Clasificacion sobre IDRiD | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible | Hugging Face (cita en la card del autor) |

## Limitaciones y advertencias
- Solapamiento con el test: el encoder se preentreno con imagenes de RFMiD, incluido el split de test, por lo que las metricas de AUROC 0,980 y accuracy 0,792 no corresponden a un modelo que nunca haya visto esas imagenes. Cualquier comparacion con modelos entrenados sin fuga debe hacerse con cautela.
- Solo uso en investigacion: la model card indica explicitamente que no es apto para diagnostico.
- Desbalanceo de clases: un AUROC alto convive con balanced accuracy de 0,504 y macro F1 de 0,449, valores que indican un rendimiento debil en clases minoritarias. El umbral por defecto puede no ser adecuado para decisiones sensibles.
- Reconstruccion, no entrenamiento: la cabeza es una regresion logistica sobre caracteristicas estandarizadas; no se documenta calibracion de probabilidades ni validacion externa en cohortes distintas de RFMiD.
- Dependencia de version de libreria: v2 requiere una release de `tysirai` posterior a v0.1.6; con versiones anteriores se carga v1, que incluye una copia de los pesos.
- Sin datos de sesgo demografico, subgrupos de edad, etnia o tipo de camara, no es posible evaluar equidad de las predicciones.
- Idiomas no aplicables (modelo de imagen); no hay soporte de texto ni de interaccion conversacional.
- Licencia: Apache-2.0 para codigo y pesos, pero los datos de entrenamiento tienen condiciones propias (varios segun el paper FLAIR y CC-BY-4.0 para RFMiD), lo que conviene revisar antes de un uso comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/tysirai/FLAIR-RFMiD-Risk
- Paper FLAIR (Medical Image Analysis 99, 103357, 2025): Silva-Rodriguez et al., "A Foundation Language-Image Model of the Retina (FLAIR): encoding expert knowledge in text supervision"
- Codigo original de FLAIR: https://github.com/jusiro/FLAIR
- Pesos originales del encoder: https://huggingface.co/jusiro2/FLAIR/resolve/5f6bdd0a068353dc41a896ba3abdd7c0f6d35938/model.safetensors
- Receta citada en la card: `src/tysirai/packs/retina/recipes/flair-rfmid-risk-v1.yaml` (sin URL publica disponible)
- Resultado de busqueda web proporcionado (sin relacion tematica con el modelo): https://flourishingplants.com/using-coffee-grounds-on-plants/
