# xinjiu/NavGen

## Resumen

NavGen es un conjunto de adaptadores LoRA de rango 64 desarrollados por xinjiu que adaptan el modelo base Wan-AI/Wan2.2-TI2V-5B para generacion de video de navegacion condicionada por imagen, orientada a entornos embodied (agentes que se desplazan por un espacio fisico o simulado). El modelo resuelve la continuacion de video largo a partir de latentes de historial limpios, lo que permite encadenar fragmentos de video coherentes en el tiempo sin degradacion acumulada.

Se distribuyen tres adaptadores correspondientes a tres etapas de entrenamiento: ajuste supervisado (SFT), destilacion de consistencia continua simplificada (sCM) y destilacion por emparejamiento de distribuciones (DMD). Las dos ultimas permiten inferencia en cuatro pasos mediante un sampler en espacio RF, reduciendo drasticamente el coste computacional frente al muestreo por flow matching del modelo base.

El modelo es relevante ahora porque aplica tecnicas de destilacion de difusion a video generativo de mundos navegables, un area emergente para entrenamiento de agentes y simulacion. La licencia Apache 2.0 y el formato safetensors facilitan su integracion en pipelines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre Wan-AI/Wan2.2-TI2V-5B (modelo de difusion texto/imagen a video) |
| Parametros totales | No disponible para los adaptadores; el modelo base Wan2.2-TI2V-5B tiene 5.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de video; la longitud se mide en fotogramas/segmentos) |
| Tipos de cuantizacion | No disponible; los adaptadores se publican en BF16 y FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

NavGen no es un modelo independiente sino un conjunto de adaptadores LoRA de rango 64 que se aplican sobre Wan2.2-TI2V-5B, un modelo de difusion de 5.000 millones de parametros para generacion de video a partir de texto o imagen. Los adaptadores modifican el modelo base para la tarea especifica de generacion de video de navegacion condicionada por imagen y continuacion desde latentes de historial limpios, lo que permite generar secuencias de video largas por concatenacion de segmentos.

El entrenamiento se estructura en tres etapas documentadas en la model card. La primera es un ajuste supervisado (SFT) con backup en el paso 10.000 en BF16, que actua como profesor. La segunda es una destilacion de consistencia continua simplificada (sCM) con pesos EMA en FP32, con backup en el paso 21.000 (la configuracion de lanzamiento de DMD referencia el EMA del paso 20.000, y el adaptador publicado es el EMA del paso 21.000 de la misma ejecucion). La tercera es una destilacion por emparejamiento de distribuciones (DMD) con pesos de estudiante en BF16, con backup en el paso 40.000. Los numeros de paso son las etiquetas originales de backup.

La innovacion tecnica principal es la destilacion en cuatro pasos (sampler en espacio RF) para las etapas sCM y DMD, frente al muestreo por flow matching de la etapa SFT. No se dispone de datos sobre el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) condicionada por prompt de texto.
- Generacion de video de navegacion embodied, con continuacion de secuencias a partir de latentes de historial limpios.
- Generacion de video largo mediante encadenamiento de segmentos con prompts numerados por parte.
- Inferencia acelerada en cuatro pasos con los adaptadores sCM y DMD (sampler en espacio RF).
- Inferencia por flow matching con el adaptador SFT.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Simulacion de entornos para entrenamiento de agentes: NavGen genera trayectorias de video navegables condicionadas por una imagen inicial, lo que permite crear datos sinteticos de observacion para agentes embodied sin necesidad de un simulador fisico.
- Generacion de video largo por segmentos: el modelo puede continuar un video desde latentes de historial limpios, encadenando fragmentos con prompts numerados para producir secuencias extensas y coherentes.
- Prototipado rapido de escenas navegables: con los adaptadores DMD o sCM en cuatro pasos, se pueden generar clips de navegacion en segundos para iterar sobre disenos de entorno o rutas.
- Investigacion en world models: el modelo sirve como base para experimentos de modelado del mundo, donde la coherencia temporal de la continuacion es critica.
- Generacion de datos de aumento para vision por computador: clips de navegacion sinteticos para entrenar modelos de percepcion o localizacion.
- Demostraciones interactivas de navegacion: integrado en una interfaz que recibe una imagen y un prompt, el modelo produce un clip de desplazamiento por el entorno.
- Evaluacion de tecnicas de destilacion de difusion: los tres adaptadores publicados permiten comparar flow matching frente a destilacion en cuatro pasos sobre la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base Wan2.2-TI2V-5B tiene 5.000 millones de parametros; en BF16 requiere aproximadamente 10 GB solo para pesos, mas memoria para latentes y activaciones de video, por lo que se estima un minimo practico de 16-24 GB en funcion de la resolucion y la longitud del clip.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del modelo base, se espera que requiera GPU de gama alta (A100, H100, RTX 4090) para inferencia comoda.
- Cabe en GPU consumer: no confirmado; el modelo base de 5B en BF16 probablemente no cabe en GPUs de 8-12 GB sin cuantizacion, y no se documentan opciones de cuantizacion para estos adaptadores.
- Opciones de despliegue: el codigo oficial NavGen (repositorio GitHub) con el snapshot oficial de Wan2.2-TI2V-5B y el adaptador seleccionado. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las etapas sCM y DMD usan un sampler de cuatro pasos, lo que reduce el numero de evaluaciones del modelo frente al flow matching de SFT, pero no se publican tiempos concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| NavGen (adaptadores sobre Wan2.2-TI2V-5B) | Base 5B; LoRA rango 64 | Video largo por segmentos; continuacion desde latentes | Apache 2.0 | Hugging Face (xinjiu/NavGen) |
| Wan-AI/Wan2.2-TI2V-5B (modelo base) | 5B | Generacion imagen/texto a video; sin adaptacion a navegacion | No disponible en la informacion | Hugging Face (Wan-AI) |
| Alternativas de video generativo de tamano similar | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre NavGen y otros modelos de generacion de video en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: al ser un modelo generativo de video, puede producir contenido visual inconsistente con el entorno real o el prompt; no se documentan metricas de fidelidad.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados ni limites de longitud de video; la continuacion depende de latentes de historial limpios y de prompts numerados por segmento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Wan2.2-TI2V-5B tiene su propia licencia que debe verificarse antes de uso en produccion.
- Caveat importante: los adaptadores requieren el snapshot oficial de Wan2.2-TI2V-5B y el codigo NavGen; no son autocontenidos. El adaptador sCM publicado es el EMA del paso 21.000, mientras que la configuracion de lanzamiento de DMD referencia el EMA del paso 20.000, lo que introduce una discrepancia menor entre configuracion y pesos publicados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria ni evidencia de robustez en produccion.
- No se documentan opciones de cuantizacion, lo que limita el despliegue en hardware con poca VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/xinjiu/NavGen
- Pagina del proyecto: https://xinjiu612.github.io/NavGen/
- Paper: https://arxiv.org/abs/2609.30770
- Codigo: https://github.com/xinjiu612/NavGen-code
- Dataset completo: https://www.modelscope.cn/datasets/xinjiu612/world_model_data
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
