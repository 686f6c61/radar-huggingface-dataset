# zelusmeetai/ACE-Step-1.5-Turbo-QNN-SM8475

## Resumen

ACE-Step-1.5-Turbo-QNN-SM8475 es un paquete de binarios de contexto QNN HTP del decodificador VAE de ACE-Step 1.5 Turbo, compilados por el usuario zelusmeetai para el SoC Qualcomm Snapdragon SM8475 con QAIRT 2.52 en precisión FP16. No es un modelo entrenado desde cero, sino una conversión de pesos GGUF provenientes de `Serveurperso/ACE-Step-1.5-GGUF` a formato ejecutable sobre el Neural Processing Unit (HTP) de Qualcomm.

El objetivo es habilitar generación de música en dispositivo (on-device) dentro de la aplicación Túi AI, evitando la dependencia de servidores externos. Al tratarse únicamente del decodificador VAE, no cubre el pipeline completo de generación: el resto de componentes (encoder de texto, modelo de difusión o transformer de audio) deben aportarse por separado.

La relevancia actual radica en la creciente demanda de inferencia local en móviles para tareas generativas multimedia, donde QNN permite aprovechar aceleradores heterogéneos (HTP, DSP, GPU Adreno) con menor consumo energético que la CPU. El repositorio ocupa 0,2 GB y se publica bajo licencia MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE decoder (componente de ACE-Step 1.5 Turbo) compilado como contexto QNN HTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (QAIRT 2.52); pesos fuente en GGUF |
| Idiomas soportados | no disponible (la salida es audio musical, sin texto) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN HTP (compilados desde GGUF) |

## Arquitectura y entrenamiento

El artefacto contiene exclusivamente el decodificador VAE de ACE-Step 1.5 Turbo compilado para el HTP de Qualcomm mediante QAIRT 2.52 en FP16. El flujo de conversión parte de los pesos GGUF publicados por `Serveurperso` y aplica la cadena de compilación de Qualcomm Neural Network (QNN) para generar binarios de contexto ejecutables en el SoC SM8475 (Snapdragon 8 Gen 1).

No se ha realizado reentrenamiento ni ajuste fino: la model card indica explícitamente «converted for on-device music generation in the Túi AI app; no retraining». No se especifican datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, ya que corresponden al modelo base ACE-Step 1.5 Turbo del equipo ACE-Step y no se documentan en esta conversión.

## Capacidades

- Decodificación VAE de latentes de audio a forma de onda, componente final del pipeline de generación musical de ACE-Step 1.5 Turbo.
- Ejecución acelerada sobre HTP de Qualcomm (SM8475) mediante contextos QNN compilados.
- Integración en aplicación móvil (Túi AI) para generación de música en dispositivo.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling ni de soporte de agentes.
- No hay capacidades multilingües documentadas.
- No se documentan modos especiales como thinking, visión o audio de entrada.

## Casos de uso

- Generación musical en dispositivo dentro de la app Túi AI: el decodificador convierte latentes producidos por el modelo de difusión en audio reproducible sin enviar datos a la nube.
- Aplicaciones de creación musical offline: útil en escenarios sin conectividad, donde el usuario compone melodías o pistas breves desde el móvil.
- Prototipado de pipelines de audio generativo en Android con aceleración HTP, integrando el VAE con un encoder de texto y un modelo de difusión ejecutados en paralelo en CPU/GPU.
- Reducción de costes de inferencia en servicios móviles: al ejecutar el decodificador localmente se evita el coste de servidor asociado al paso final del pipeline.
- Investigación sobre despliegue de modelos generativos en Snapdragon: sirve como ejemplo reproducible de conversión GGUF → QNN para SM8475.
- Integración en herramientas DAW móviles o apps de edición de audio que necesiten síntesis de fragmentos musicales a partir de latentes precalculados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm Snapdragon SM8475 (Snapdragon 8 Gen 1) con HTP compatible con QAIRT 2.52.
- No es ejecutable en GPU de escritorio (NVIDIA, AMD) ni en Apple Silicon: los binarios de contexto QNN son específicos del HTP y de la versión de QAIRT.
- VRAM/uso de memoria: no disponible; el tamaño del repositorio es de 0,2 GB, lo que da una cota superior del espacio en disco ocupado por los binarios.
- No cabe en GPU consumer estándar por incompatibilidad de formato, no por tamaño.
- Opciones de despliegue: runtime QNN de Qualcomm (QAIRT 2.52) sobre Android; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step-1.5-Turbo-QNN-SM8475 | Binarios QNN HTP del VAE decoder | no disponible | no disponible | MIT | Hugging Face (repo de 0,2 GB) |
| ACE-Step 1.5 GGUF (Serveurperso) | Pesos GGUF del pipeline | no disponible | no disponible | MIT (heredada) | Hugging Face |
| ACE-Step 1.5 Turbo (equipo ACE-Step) | Modelo base de generación musical | no disponible | no disponible | MIT | Repositorio del equipo ACE-Step |

No se dispone de datos suficientes para comparar rendimiento numérico entre estas variantes.

## Limitaciones y advertencias

- Solo contiene el decodificador VAE: no es un modelo autónomo de generación musical; requiere los demás componentes del pipeline ACE-Step 1.5 Turbo.
- Dependencia estricta de hardware: los binarios QNN están compilados para SM8475 y QAIRT 2.52; no funcionan en otros SoC ni versiones de QAIRT sin recompilación.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria ni pruebas de terceros.
- No se documentan sesgos, idiomas, métricas de calidad de audio ni evaluación perceptual.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base ACE-Step 1.5 y de los pesos GGUF de origen.
- Al ser una conversión automática sin reentrenamiento, la calidad de audio depende íntegramente del VAE original; no se han publicado comparativas frente a la versión FP32/FP16 sin cuantizar en HTP.
- No hay información sobre alucinaciones ni sobre comportamiento en entradas fuera de distribución, aunque al ser un decodificador VAE el riesgo principal es la degradación de calidad de audio.

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/ACE-Step-1.5-Turbo-QNN-SM8475
- Pesos GGUF de origen: https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
- Modelo base ACE-Step 1.5 Turbo (equipo ACE-Step): no disponible como enlace directo en la información proporcionada.
