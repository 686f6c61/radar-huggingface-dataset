# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit es una cuantización en 8 bits para Apple Silicon (formato MLX) del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario netprojects. El modelo original de NVIDIA es un mixture-of-experts con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, disenado para programación agéntica, uso de herramientas y razonamiento, con una longitud de contexto de 1 millón de tokens. La build ocupa 33,6 GB en disco y se ejecuta en la librería estándar mlx-lm sin necesidad de código remoto.

La relevancia de esta build radica en la técnica LayerFit v3, una receta de cuantización que ajusta el rango de redondeo de cada grupo de pesos según la importancia de la entrada sobre texto de muestra. En los 23 niveles de expertos, cada experto se redondea con el texto que realmente se enruta hacia él, lo que reduce la divergencia respecto al modelo original a igual tamano. Según los datos del autor, la KL frente al original baja de 0,0063 a 0,0058 en respuestas propias y de 0,0204 a 0,0155 en documentos, comparado con el redondeo independiente por peso.

La ficha se orienta a desarrolladores e investigadores que quieran evaluar si esta cuantización concreta es adecuada para inferencia local en Mac con Apple Silicon, especialmente en máquinas de 64 GB o más, donde el modelo completo cabe con margen para contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts híbrida nemotron_h (Mamba + atención), 23 niveles de expertos con 128 expertos por nivel |
| Parametros totales | 30B (según model card; recuento no verificado) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 8 bits en expertos, atención, capas Mamba y experto compartido; embeddings y capa de salida en 8 bits; routers y normas en BF16. Receta LayerFit v3 |
| Idiomas soportados | No disponible (el texto de calibración incluye varios idiomas, pero no se detalla la cobertura) |
| Licencia | openmdw-1.1 (license_name: openmdw-1.1; license: other) |
| Formato de pesos | safetensors (MLX), librería mlx-lm |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con arquitectura nemotron_h, que combina capas Mamba y de atención. Cuenta con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, repartidos en 23 niveles de expertos con 128 expertos por nivel. NVIDIA lo disenó para programación agéntica, uso de herramientas y razonamiento, con una ventana de contexto de 1 millón de tokens. La build no aporta detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO; esa información correspondería al modelo base y no aparece en la información proporcionada.

La innovación propia de esta build es LayerFit v3, una receta de NetProjects que busca, para cada grupo de pesos, el rango de redondeo que minimiza la divergencia respecto al original usando la importancia de la entrada calculada sobre texto de muestra. En los niveles de expertos se usa el texto que efectivamente se enruta a cada experto y se conserva el redondeo más cercano al original en texto reservado para validación. El conjunto de calibración mezcla respuestas del propio modelo, texto general, código y varios idiomas, incluido el conjunto de calibración de oMLX (Apache-2.0). Los routers y las capas de normalización permanecen en BF16. La receta completa está en `layerfit-recipe.json` dentro del repositorio y en el repositorio de LayerFit del autor.

## Capacidades

- Generación de texto y conversación multi-turno con hasta 1M tokens de contexto.
- Razonamiento y modo de pensamiento; la model card menciona etiquetas think como parte de las capacidades del modelo base.
- Uso de herramientas (tool calling) y function calling; el autor indica que las llamadas a herramientas funcionan en esta build.
- Flujos agénticos y razonamiento multi-paso orientados a programación, tal como los define NVIDIA para el modelo base.
- Soporte de varios idiomas en el proceso de calibración; no se especifica la lista ni la calidad por idioma.
- Ejecución local en Apple Silicon mediante mlx-lm.

## Casos de uso

- Asistente de programación local en Mac de 64 GB o más: el modelo puede usarse con mlx-lm para autocompletar y revisar código en el editor, aprovechando tool calling para consultar el sistema de archivos o ejecutar comandos. La cuantización 8 bits conserva el 97,8 % de los aciertos de siguiente token respecto al original en respuestas propias.
- Agente de automatización de tareas largas: con 1M tokens de contexto, el modelo puede mantener en memoria el historial de un agente que ejecuta decenas de pasos y llama a herramientas externas sin perder el estado.
- Atención al cliente con contexto extenso: la ventana de 1M tokens permite incorporar manuales o historiales de conversaciones, y la build corre en local sin enviar datos a la nube, lo que facilita requisitos de privacidad.
- Análisis de documentos extensos: gracias a la ventana de contexto, se pueden procesar informes o contratos largos completos en una sola llamada, en un entorno con GPU integrada de Apple.
- Evaluación e investigación de cuantización: el repositorio incluye métricas de KL y de aciertos de siguiente token, y la receta LayerFit, lo que permite reproducir comparativas entre 8 bits, 6 bits y 4 bits en el mismo hardware.
- Prototipado de razonamiento matemático en local: el autor reporta 47/50 en GSM8K con 50 preguntas en esta build, lo que permite usar el modelo como referencia para pruebas de razonamiento sin conexión.
- Despliegue en entornos con restricciones de red: al ejecutarse con mlx-lm y pesos locales, se puede usar en instalaciones sin Internet o con politicas estrictas de salida de datos.

## Benchmarks y rendimiento

La model card incluye una tabla de calidad de cuantización. Los datos provienen del autor y comparan la build con el redondeo independiente ("plain") a igual tamano y con builds públicas de terceros.

| Build | Tamano | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico en las pruebas |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit (esta build) | 33,6 GB | 97,8 % | 95,1 % | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| Plain 8-bit, mismo tamano | 33,6 GB | 97,4 % | 94,3 % | 0,0063 | 0,0204 | 48/50 | 35,5 GB |
| oQ8e, build pública de dsif2012 | 33,6 GB | 97,8 % | 95,0 % | 0,0051 | 0,0162 | No disponible | No disponible |
| LayerFit 6-bit | 26,2 GB | 97,8 % | 94,5 % | 0,0062 | 0,0190 | 47/50 | 28,2 GB |
| LayerFit 4-bit | 18,9 GB | 96,7 % | 92,2 % | 0,0116 | 0,0397 | 46/50 | 20,8 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la información disponible; únicamente la tabla de calidad de cuantización anterior y el resultado de GSM8K con 50 preguntas.

## Requisitos de hardware

- Descarga e inferencia en aproximadamente 33,6 GB de pesos; el autor reporta 35,5 GB de memoria pico en las pruebas con esta build.
- Equipos recomendados: Mac con Apple Silicon y 64 GB de memoria unificada o más. El autor indica esta build para 64 GB y superiores; para 48 GB recomienda la versión de 6 bits (26,2 GB), que según los datos tiene una calidad muy similar y ocupa unos 7 GB menos.
- No está dirigida a GPUs de consumidor tipo NVIDIA RTX; es una build MLX para Apple Silicon. Existen ficheros GGUF para llama.cpp publicados por el mismo autor, por si se necesita otra vía de despliegue.
- Opciones de despliegue: mlx-lm en su versión estándar, sin necesidad de `--trust-remote-code`. También existe una build GGUF (para llama.cpp) y versiones de menor bitdepth (6, 4, 3, 2,5, 2 bits y variantes TCQ que sí requieren `--trust-remote-code`).
- No se proporcionan cifras de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento cuantizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B LayerFit MLX 8-bit | 30B totales / ~3B activos | 1M | KL 0,0058 (respuestas propias); GSM8K 47/50 | openmdw-1.1 | Hugging Face, MLX |
| Nemotron-Labs-Cascade-3-30B-A3B LayerFit MLX 6-bit | 30B totales / ~3B activos | 1M | KL 0,0062; GSM8K 47/50; 26,2 GB | openmdw-1.1 | Hugging Face, MLX |
| Nemotron-Labs-Cascade-3-30B-A3B oQ8e (dsif2012) | 30B totales / ~3B activos | 1M | KL 0,0051 (respuestas propias); mismo tamano 33,6 GB | No disponible en la información | Hugging Face, MLX |
| Nemotron-Labs-Cascade-3-30B-A3B GGUF (netprojects) | 30B totales / ~3B activos | 1M | No disponible | openmdw-1.1 | Hugging Face, llama.cpp |

Como referencia no se dispone de datos de modelos de la misma categoría con cuantizaciones equivalentes que permitan una comparativa directa fuera del ecosistema de esta familia.

## Limitaciones y advertencias

- La información sobre sesgos del modelo no está disponible en la model card; no se documentan sesgos conocidos.
- Riesgo de alucinación no cuantificado en la información disponible.
- La lista de idiomas soportados no se detalla; el texto de calibración incluye varios idiomas, pero no se especifica la cobertura ni la calidad por idioma.
- La cuantización introduce divergencia respecto al original: esta build conserva el 95,1 % de coincidencia de siguiente token en documentos y el 97,8 % en respuestas propias, y el resultado de GSM8K baja de 48/50 (plain 8-bit) a 47/50.
- La licencia openmdw-1.1 impone condiciones que deben revisarse antes de uso comercial; no se proporciona un resumen de sus restricciones en la información disponible.
- Es una build específica para Apple Silicon con la librería mlx-lm; en otras plataformas hay que usar los ficheros GGUF o el modelo base.
- El autor indica que la versión de 6 bits es "casi tan cercana al original y 7 GB más pequeña", y la recomienda para la mayoría de Macs; en equipos de 64 GB o más, la build de 8 bits deja poco margen para contexto largo si se usa con 35,5 GB de pico.
- Las variantes TCQ requieren `--trust-remote-code`, lo que introduce ejecución de código remoto; esta build no lo necesita.
- El recuento de parámetros no está verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build LayerFit 6-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Build LayerFit 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Build LayerFit 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build LayerFit 2-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Build LayerFit TCQ 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Build LayerFit TCQ 1.75-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Ficheros GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibración oMLX: https://github.com/jundot/omlx
- Build oQ8e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Build oQ6e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Build oQ4e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build oQ3.5e de masaomi346: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Catálogo de builds para Mac del autor: https://huggingface.co/netprojects
