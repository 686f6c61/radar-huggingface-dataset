# shwet-sheo/x-ray-analyser

## Resumen

x-ray-analyser es un repositorio publicado en Hugging Face por el usuario shwet-sheo que, mas que un modelo de pesos entrenado desde cero, funciona como una aplicacion de demostracion construida sobre dos modelos preexistentes: BiomedCLIP, empleado para identificar la region anatomica de una radiografia, y DenseNet121 de la libreria torchxrayvision, que puntua 18 hallazgos en radiografias de torax. El repositorio se presenta como una app de Streamlit ("AI X-Ray Reader") que acepta imagenes en JPG, PNG o PDF y devuelve una clasificacion de la parte del cuerpo junto con las puntuaciones de hallazgos.

La relevancia de esta ficha es limitada desde el punto de vista de la investigacion de modelos fundacionales: no hay pesos propios publicados, no se declara licencia, no se especifican idiomas ni se documenta un proceso de entrenamiento. Se trata de un contenedor de inferencia que orquesta dos modelos de vision medica conocidos, con una advertencia explicita del autor de que es solo para uso educativo y de investigacion, no un dispositivo medico.

Por tanto, esta ficha documenta lo que el repositorio declara y marca como "no disponible" todo aquello que la model card no especifica, sin inferir datos que no aparecen en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo propio; pipeline sobre BiomedCLIP (clasificacion de region anatomica) y DenseNet121 de torchxrayvision (18 hallazgos en torax) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio parece contener codigo de app Streamlit, no pesos propios) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio. La arquitectura efectiva es una cadena de inferencia: primero BiomedCLIP clasifica la imagen para determinar la region anatomica; si la imagen se identifica como radiografia de torax, se aplica DenseNet121 de torchxrayvision para puntuar 18 hallazgos clinicos. BiomedCLIP es un modelo vision-lenguaje de dominio biomedico y torchxrayvision es una libreria consolidada de modelos de vision para radiologia, pero la model card no detalla versiones concretas, checkpoints ni hiperparametros empleados.

No se documenta en la informacion disponible ningun proceso de entrenamiento, ajuste fino, dataset propio, RLHF/DPO ni innovacion tecnica adicional. La unica informacion operativa es la forma de ejecucion local mediante `pip install -r requirements.txt` y `streamlit run app.py`.

## Capacidades

- Clasificacion de la region anatomica de una radiografia a partir de una imagen en JPG, PNG o PDF mediante BiomedCLIP.
- Puntuacion de 18 hallazgos en radiografias de torax mediante DenseNet121 de torchxrayvision.
- Interfaz web de demostracion construida con Streamlit.
- Entrada de imagenes en formato JPG, PNG y PDF.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, audio ni modo thinking.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Demostracion educativa de vision medica: la app permite a estudiantes cargar una radiografia y observar como un pipeline de dos modelos asigna region anatomica y puntuaciones de hallazgos, sin pretension clinica.
- Prototipado de interfaces de triaje radiologico: sirve como esqueleto para construir una UI de Streamlit que consuma modelos de torchxrayvision en un entorno de investigacion.
- Evaluacion comparativa de modelos de vision medica: al integrar BiomedCLIP y DenseNet121, permite experimentar con la combinacion de un clasificador de region y un puntuador de hallazgos en un mismo flujo.
- Docencia en procesamiento de imagenes medicas: util para ilustrar el preprocesado de JPG, PNG y PDF y la inferencia con modelos preentrenados en un cuaderno o app local.
- Pruebas de concepto de ingesta documental: el soporte de PDF permite experimentar con radiografias embebidas en informes y extraer la imagen para su analisis.
- Base para un sistema de investigacion con validacion posterior: el codigo puede servir de punto de partida para un pipeline que, tras validacion con datos propios y revision clinica, se integre en un estudio observacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Al tratarse de inferencia con BiomedCLIP y DenseNet121, el consumo depende de los checkpoints concretos que cargue la app, que no se especifican.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; depende de los checkpoints y del framework empleado.
- Opciones de despliegue: la unica documentada es Streamlit en local (`streamlit run app.py`) y el despliegue como Space de Hugging Face segun los metadatos de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shwet-sheo/x-ray-analyser | Pipeline de demo (BiomedCLIP + DenseNet121) | No disponible | No aplica | No disponible | Hugging Face |
| torchxrayvision (DenseNet121) | Modelo de vision para torax | No disponible en esta ficha | No aplica | No disponible en esta ficha | Libreria open source |
| BiomedCLIP | Modelo vision-lenguaje biomedico | No disponible en esta ficha | No aplica | No disponible en esta ficha | Publicado por Microsoft |

La comparacion directa no es posible con los datos proporcionados: x-ray-analyser no publica pesos ni metricas propias, por lo que se limita a orquestar los dos modelos anteriores.

## Limitaciones y advertencias

- El propio autor declara que es una demo educativa y de investigacion, no un dispositivo medico, y que no debe usarse para decisiones clinicas.
- No se especifica licencia, lo que impide determinar si el uso comercial esta permitido.
- No se publican pesos propios ni detalles de los checkpoints de BiomedCLIP y DenseNet121 utilizados, lo que dificulta la reproducibilidad.
- No hay informacion sobre sesgos, composicion de datos de entrenamiento ni poblaciones de validacion.
- Riesgo de alucinacion o falsos positivos/negativos inherente a cualquier modelo de vision medica sin validacion clinica; no se reportan metricas de sensibilidad ni especificidad.
- El alcance se limita a clasificacion de region anatomica y 18 hallazgos en torax; no cubre otras modalidades ni informes radiological completos.
- No se declaran idiomas soportados ni capacidades de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shwet-sheo/x-ray-analyser
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
