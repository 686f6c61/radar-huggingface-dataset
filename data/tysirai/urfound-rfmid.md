# tysirai/UrFound-RFMiD

## Resumen

UrFound-RFMiD es un modelo de clasificacion multilabel de imagenes medicas de retina, publicado por el usuario tysirai bajo el identificador `tysirai/UrFound-RFMiD`. No es un modelo entrenado desde cero: es un grafo de inferencia que combina el encoder preentrenado UrFound (Yu et al., MICCAI 2024) con una cabeza lineal de regresion logistica por etiqueta, ajustada sobre las 1.920 imagenes del split oficial de entrenamiento de RFMiD para predecir 28 etiquetas de enfermedad.

El modelo se distribuye como un paquete `hosted` de la libreria `tysirai`, con una interfaz declarada de entrada `images` (tipo imagen) y salidas `multilabel:logits` y `multilabel:probs` (tensores de forma `[B, K]`). Los pesos del encoder no se alojan en el repositorio: se cargan desde `yyyyk/UrFound` en el commit `44c2700f9225518259cc18d1e3246478f20af8d0` con verificacion SHA-256, y la carpeta del modelo contiene unicamente la cabeza lineal.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de adaptacion de un foundation model de retina a una tarea concreta de cribado multi-enfermedad con un coste de ajuste minimo (solo una cabeza lineal sobre caracteristicas congeladas) y con metricas publicadas (AUROC medio de 0,919 en el split de test de RFMiD). El autor advierte explicitamente de que es para uso de investigacion y no para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder UrFound (vision, preentrenado con knowledge-guided masked modeling) congelado + cabeza lineal de regresion logistica por etiqueta (28 etiquetas) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; la carpeta del modelo solo contiene la cabeza lineal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de clasificacion de imagen; sin etiquetas de idioma) |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: varios (datasets publicos del paper FLAIR) y CC-BY-4.0 (RFMiD) |
| Formato de pesos | safetensors para la cabeza lineal; el encoder se carga externamente desde `yyyyk/UrFound` (`urfound_mm.pth`) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de dos etapas. La primera es el encoder UrFound, un modelo de vision preentrenado mediante knowledge-guided masked modeling segun el paper *UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling* (Yu et al., MICCAI 2024). Este encoder se mantiene congelado y se carga desde su repositorio original en el commit `44c2700f9225518259cc18d1e3246478f20af8d0`, con comprobacion de integridad SHA-256.

La segunda etapa es una cabeza de clasificacion multilabel compuesta por 28 regresiones logisticas independientes (una por etiqueta de enfermedad de RFMiD), ajustadas con scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion plegada dentro de la cabeza. El hiperparametro de regularizacion es C = 0,01, seleccionado por AUROC medio en el split oficial de validacion. El ajuste se realizo sobre las 1.920 imagenes del split oficial de entrenamiento de RFMiD. La receta de ajuste esta registrada como `probe/1` en `src/tysirai/packs/retina/recipes/urfound-rfmid-v1.yaml`.

Un detalle tecnico importante: el encoder fue preentrenado con los datasets publicos del paper FLAIR y con `tysirai/RFMiD-Cls@v1`, lo que incluye imagenes del split de test de RFMiD. Por tanto, las metricas de test no corresponden a un modelo que nunca haya visto esas imagenes, y el propio autor lo señala como caveat de fidelidad de la evaluacion.

## Capacidades

- Clasificacion multilabel de imagenes de fondo de ojo en 28 etiquetas de enfermedad de RFMiD.
- Salida de logits (`multilabel:logits`) y probabilidades opcionales (`multilabel:probs`) con forma `[B, K]` para lotes de tamano B y K = 28 etiquetas.
- Procesamiento por lotes (`B` arbitrario) sobre entradas de tipo imagen.
- Extraccion de caracteristicas de retina mediante el encoder UrFound subyacente, reutilizable para otras tareas de clasificacion con cabezas nuevas.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision general fuera del dominio retinal ni capacidades multilingues.

## Casos de uso

- Cribado preliminar de retinopatias en investigacion: el modelo devuelve 28 probabilidades por imagen, lo que permite priorizar casos con alta probabilidad de hallazgo para revision por un oftalmologo en estudios retrospectivos.
- Baseline reproducible para comparar metodos de clasificacion retinal: al fijar el encoder y publicar la receta exacta de la cabeza (C = 0,01, estandarizacion plegada, 1.920 imagenes), sirve como referencia controlada frente a enfoques de fine-tuning completo.
- Evaluacion de tecnicas de adaptacion ligera: permite medir cuanto se gana o se pierde al sustituir una sonda lineal por otras cabezas (MLP, atencion, etc.) sobre las mismas caracteristicas congeladas.
- Prototipado de pipelines de analisis de fondo de ojo: la interfaz `tysirai.load("hf://tysirai/UrFound-RFMiD@v1")` con entrada `images` y salida `[B, K]` facilita integrar el modelo en cuadernos de investigacion y scripts de evaluacion.
- Estudio de sesgo y cobertura de etiquetas en RFMiD: las 28 salidas independientes permiten analizar el rendimiento por enfermedad y detectar etiquetas con pocos positivos en el conjunto de entrenamiento.
- Docencia y formacion en modelos fundacionales medicos: el caso ilustra el patron encoder congelado mas sonda lineal, con pesos externos verificados por SHA-256 y metricas de test documentadas.
- Analisis de solapamiento train/test en modelos preentrenados: el caveat declarado sobre el preentrenamiento con imagenes de test lo convierte en un caso practico para discutir fuga de datos en benchmarks medicos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| AUROC medio | 0,919 (intervalo del 95 %: 0,896 a 0,947) | RFMiD test split (protocolo `retina/rfmid@v1`) | El encoder fue preentrenado con imagenes de RFMiD, test incluido |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y la carpeta del modelo solo contiene la cabeza lineal; el consumo real depende del encoder UrFound cargado desde `yyyyk/UrFound`.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la unica via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/UrFound-RFMiD@v1")`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de vision de clasificacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/UrFound-RFMiD | No disponible | No aplica (vision) | AUROC medio 0,919 en RFMiD test (con fuga de test en el preentrenamiento) | MIT (codigo y pesos) | Hugging Face, via libreria `tysirai` |
| yyyyk/UrFound (encoder original) | No disponible | No aplica (vision) | No disponible en la informacion proporcionada | MIT | Hugging Face (`yyyyk/UrFound`, commit `44c2700f`) |
| Modelos especificos de RFMiD | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Uso de investigacion unicamente: el autor indica explicitamente que el modelo no es para diagnostico.
- Fuga de datos en la evaluacion: el encoder se preentreno con imagenes de RFMiD, incluido el split de test, por lo que el AUROC de 0,919 no es comparable al de un modelo que nunca haya visto esas imagenes.
- Alcance muy restringido: solo clasifica las 28 etiquetas de RFMiD sobre imagenes de fondo de ojo; no es un modelo generalista de vision ni de texto.
- Dependencia de pesos externos: el encoder no se aloja en el repositorio del modelo y se descarga desde `yyyyk/UrFound` en un commit concreto; un cambio o indisponibilidad de ese repositorio rompe la inferencia.
- Cabeza lineal simple: al ser regresion logistica por etiqueta sobre caracteristicas congeladas, no captura interacciones entre etiquetas ni se beneficia de fine-tuning del encoder.
- Desbalance de clases: RFMiD tiene etiquetas con muy pocos positivos; el ajuste con C = 0,01 y 1.920 imagenes puede degradar el rendimiento en las clases minoritarias, aunque no se publican metricas por etiqueta.
- Sin informacion sobre sesgos demograficos, calibracion de probabilidades fuera del conjunto de validacion ni comportamiento con imagenes de otras poblaciones o dispositivos.
- Sin datos de cuantizacion, latencia ni requisitos de hardware, lo que dificulta planificar un despliegue en produccion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/UrFound-RFMiD
- Encoder original en Hugging Face: https://huggingface.co/yyyyk/UrFound
- Pesos del encoder (commit fijado): https://huggingface.co/yyyyk/UrFound/resolve/44c2700f9225518259cc18d1e3246478f20af8d0/urfound_mm.pth
- Codigo original de UrFound: https://github.com/yukkai/UrFound
- Paper de referencia: Yu et al., UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling, MICCAI 2024
