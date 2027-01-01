# zelusmeetai/ACE-Step-1.5-Turbo-QNN-SM8850

## Resumen

ACE-Step-1.5-Turbo-QNN-SM8850 es un paquete de binarios de contexto QNN HTP del decodificador VAE de ACE-Step 1.5 Turbo, compilados específicamente para el SoC Snapdragon SM8850 de Qualcomm con QAIRT 2.52 en precisión FP16. Lo publica el usuario zelusmeetai y deriva de los pesos GGUF de ACE-Step 1.5 Turbo alojados en el repositorio Serveurperso/ACE-Step-1.5-GGUF, a su vez basados en el modelo original ACE-Step 1.5 Turbo del equipo ACE-Step.

El objetivo es la generación de música en dispositivo (on-device) dentro de la aplicación Túi AI, aprovechando el acelerador neuronal Hexagon (HTP) de los chips Snapdragon en lugar de ejecutar el decodificador VAE en CPU o GPU. No se ha realizado ningún reentrenamiento: es una conversión y compilación de los pesos originales para el runtime de Qualcomm.

Su relevancia es acotada pero concreta: permite integrar la etapa de decodificación de audio de un modelo de generación musical en entornos móviles sin conexión a servidores, con licencia MIT. El repositorio ocupa 0,4 GB y no cuenta todavía con descargas ni valoraciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador VAE de ACE-Step 1.5 Turbo compilado como binarios de contexto QNN HTP (QAIRT 2.52) |
| Parametros totales | no disponible (solo se distribuye el decodificador VAE compilado; el repo pesa 0,4 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (componente de audio, no de texto) |
| Tipos de cuantizacion | FP16 (precisión de compilación QNN); pesos de origen en GGUF según la model card |
| Idiomas soportados | no disponible (salida de audio musical, no texto) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN HTP (compilados para Snapdragon SM8850); origen GGUF |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo, sino la porción correspondiente al decodificador VAE de ACE-Step 1.5 Turbo, convertida a binarios de contexto QNN para el backend HTP de Qualcomm. Los binarios se compilaron con QAIRT 2.52 en FP16 y están orientados exclusivamente al SoC SM8850, por lo que no son portables a otros Snapdragon sin recompilación.

No hay información sobre el entrenamiento del modelo base en la model card: no se detallan tokens, composición del dataset ni técnicas de alineación como RLHF o DPO. La conversión declarada es únicamente de formato y compilación, sin reentrenamiento ni ajuste fino. Tampoco se documentan innovaciones técnicas propias de esta conversión más allá del uso del acelerador HTP para reducir latencia en dispositivo.

## Capacidades

- Decodificación de latentes a audio: es el componente VAE que convierte representaciones latentes en forma de onda musical.
- Generación de música en dispositivo: pensado para ejecutarse en el HTP de Snapdragon SM8850 dentro de la app Túi AI.
- Ejecución offline: al ser binarios locales, no requiere conexión a servidores externos.
- Aceleración por hardware: aprovecha el acelerador Hexagon (HTP) mediante QNN.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.
- No se documenta soporte de etiquetas think ni modos de razonamiento.

## Casos de uso

- Generación musical offline en móvil: la app Túi AI puede decodificar latentes a audio directamente en el HTP del SM8850, evitando el envío de datos a la nube y reduciendo la latencia de la etapa final del pipeline.
- Prototipado de pipelines de música generativa en dispositivo: desarrolladores con dispositivos SM8850 pueden integrar este decodificador con un encoder y un modelo generador de latentes para experimentar con generación local.
- Aplicaciones de creación musical sin conectividad: escenarios como grabación en campo, aviones o zonas sin cobertura donde no es viable depender de una API.
- Privacidad en la generación de contenido: al ejecutarse localmente, el audio intermedio no sale del dispositivo, lo que resulta útil en aplicaciones con requisitos de confidencialidad.
- Investigación sobre despliegue de modelos generativos en NPU móvil: sirve como referencia de cómo compilar un decodificador VAE con QAIRT 2.52 y medir rendimiento en HTP.
- Integración en apps de karaoke o edición musical: generación de pistas o variaciones decodificadas localmente para su posterior mezcla en la app.
- Evaluación comparativa de backends: comparar latencia y calidad del decodificador en HTP frente a ejecuciones en CPU o GPU con los mismos pesos GGUF de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- SoC objetivo: Qualcomm Snapdragon SM8850 exclusivamente; los binarios de contexto QNN están compilados para ese chip y esa versión de QAIRT (2.52).
- VRAM/RAM: no disponible; el repositorio ocupa 0,4 GB, lo que da una cota superior del espacio de almacenamiento necesario.
- GPU: no aplica; la ejecución se realiza en el HTP (Hexagon Tensor Processor) mediante QNN, no en GPU de escritorio.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no aplica a este artefacto; para esos entornos habría que usar los pesos GGUF originales con otro runtime.
- Opciones de despliegue: runtime QNN de Qualcomm con QAIRT 2.52 sobre SM8850; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos binarios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dispositivo objetivo | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step-1.5-Turbo-QNN-SM8850 | Decodificador VAE en binarios QNN | Snapdragon SM8850 (HTP) | FP16 | MIT | Hugging Face (zelusmeetai) |
| ACE-Step-1.5-GGUF | Pesos GGUF del modelo base | CPU/GPU genérica | GGUF (cuantizaciones no detalladas) | MIT (según origen) | Hugging Face (Serveurperso) |
| ACE-Step 1.5 Turbo (original) | Modelo de generación musical completo | Servidor/GPU | no disponible | MIT (según la model card) | Repositorio del equipo ACE-Step |

No se dispone de datos de rendimiento ni de otros artefactos QNN comparables en la información proporcionada.

## Limitaciones y advertencias

- Exclusividad de hardware: los binarios solo funcionan en Snapdragon SM8850 con QAIRT 2.52; no son portables a otros SoC ni a versiones distintas del runtime sin recompilación.
- Componente parcial: solo incluye el decodificador VAE, no el modelo generador completo; no puede producir música por sí solo.
- Sin datos de evaluación: no hay benchmarks, métricas de calidad de audio ni medidas de latencia publicadas.
- Sin información de sesgos: no se documentan sesgos del modelo base ni del proceso de conversión.
- Riesgo de alucinación: no aplica en el sentido habitual de texto, pero no hay garantías documentadas sobre la fidelidad del audio generado.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda verificar las condiciones del modelo base ACE-Step 1.5 Turbo y de los pesos GGUF de origen.
- Madurez: el repositorio tiene 0 descargas y 0 likes, creado y actualizado el mismo día, sin evidencia de uso en producción.
- Model card muy escueta: faltan detalles sobre cuantización exacta, procedimiento de compilación y requisitos de memoria en HTP.

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/ACE-Step-1.5-Turbo-QNN-SM8850
- Pesos GGUF de origen: https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
- Modelo original ACE-Step 1.5 Turbo (equipo ACE-Step): no disponible (no se incluye URL en la información proporcionada)
