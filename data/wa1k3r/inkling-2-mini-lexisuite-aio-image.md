# Wa1k3r/Inkling-2-Mini-LexiSuite-AIO-Image

## Resumen

Inkling-2-Mini-LexiSuite-AIO-Image es una imagen de arranque USB (no un conjunto de pesos al uso) publicada por Wa1k3r que contiene LexiSuite Developer, una suite de inferencia local escrita en Rust, junto con una cuantización del modelo Inkling-2-Mini de Thinking Machines Lab. El objetivo es eliminar toda la fricción de despliegue: se escribe la imagen en un lápiz USB de 32 GB o más, se arranca un PC desde él y el modelo queda servido en la GPU del propio equipo, sin descargas adicionales ni servicios en la nube.

El modelo subyacente es Inkling-2-Mini, un transformer de mezcla de expertos (MoE) publicado bajo licencia Apache 2.0, cuantizado aquí en un único archivo GGUF de 18,3 GB que combina expertos en NVFP4 (copiados bit a bit del checkpoint original) con matrices de atención en Q8_0 ajustadas mediante GPTQ calibrado. El paquete incluye además el draft head del propio modelo empaquetado en el archivo, lo que habilita decodificación especulativa, y un kit de desarrollo Rust offline en la partición de datos.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un artefacto de distribución de un modelo open source orientado a hardware Radeon (RDNA3, RX 7900 XTX) con motor Vulkan, arranque seguro firmado con certificado de desarrollo y un modelo MoE cuantizado en un formato híbrido NVFP4/GPTQ. Es material de interés para desarrolladores que evalúan despliegues locales de LLM en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); arquitectura interna del modelo base no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero no se publica el número de parámetros activos) |
| Longitud de contexto | 65.536 tokens (contexto probado en la imagen; no se indica si es el máximo del modelo) |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits float del fabricante); matrices de atención en Q8_0 con GPTQ calibrado; resto en Q8_0 o precisión original; archivo GGUF de 18,3 GB |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 para el modelo; LexiSuite: gratuita para uso privado, investigación y educativo, 100 USD por instancia y año para uso comercial |
| Formato de pesos | GGUF (archivo único con draft head empaquetado) dentro de una imagen de disco `.img.xz` de 19,2 GB (27,1 GB escrita) |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de Thinking Machines Lab, un transformer con mezcla de expertos. La información disponible no detalla el número de capas, dimensiones, número de expertos ni el volumen o composición de los datos de entrenamiento, ni si se aplicaron etapas de RLHF o DPO. Lo que sí se documenta es el proceso de cuantización: los expertos se conservan en NVFP4 copiados bit a bit desde el checkpoint, las matrices de atención se cuantizan a 8 bits con redondeo calibrado GPTQ y el resto de tensores queda en Q8_0 o en su precisión original. El draft head del modelo va empaquetado en el mismo GGUF, lo que permite decodificación especulativa sin un modelo auxiliar separado.

El componente diferencial de este artefacto es LexiSuite Developer (versión `d85535a`), una suite completa en Rust que incluye LexiOS sobre Linux 7.4-rc6 y LexiKernel, el motor de inferencia LexiEngine, el panel de control LexiPanel y el agente LexiAgent. La versión documentada incorpora un enjambre de agentes (un agente líder reparte tareas entre trabajadores sobre el mismo motor), funciones Knowledge y Tables para búsqueda documental y cálculo exacto sobre tablas de datos, y utilidades de ajuste y abliteración sobre modelos de cualquier precisión. El motor usa Vulkan sobre GPU Radeon RDNA3.

## Capacidades

- Generación de texto en inglés con contexto largo (probado hasta 55.096 tokens de prompt con una ventana de 65.536).
- Razonamiento de múltiples pasos mediante el agente LexiAgent y el modo de enjambre de agentes (agente líder que delega en trabajadores).
- Búsqueda sobre documentos propios (Knowledge) y cálculo exacto de respuestas a partir de tablas de datos (Tables).
- Decodificación especulativa gracias al draft head empaquetado en el GGUF.
- Ajuste fino y abliteración sobre el modelo desde la propia suite.
- Desarrollo de código offline: la partición de datos incluye la toolchain Rust 1.100.1, un almacén de crates y las herramientas `lexi-dev`, de modo que se compila sin red.
- Servicio de inferencia local accesible por navegador a través de LexiPanel, con autenticación por contraseña y TLS con certificado propio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; la entrada y la salida son texto.
- Capacidades multilingües: limitadas al inglés según la metadata del modelo.

## Casos de uso

- Estación de trabajo de IA local sin configuración: escribir la imagen en un USB, arrancar el PC y disponer del modelo servido en la GPU sin instalar drivers, motores ni descargar pesos. Adecuado para entornos con red restringida o requisitos de confidencialidad.
- Evaluación de modelos MoE cuantizados en GPU Radeon: la imagen permite medir rendimiento real de un MoE en NVFP4/GPTQ sobre una RX 7900 XTX con 24 GB, con 20,6 GB de memoria ocupada tras la carga y contexto de 65.536 tokens.
- Procesamiento de documentos largos en local: con prompts verificados de hasta 55.096 tokens, el modelo sirve para resumir, extraer y responder preguntas sobre contratos, informes o expedientes que no deben salir del equipo.
- Automatización de tareas con agentes: el enjambre de agentes de LexiSuite permite dividir un objetivo en subtareas ejecutadas por trabajadores sobre el mismo motor, útil para pipelines de análisis o generación de informes.
- Análisis de datos tabulares: la función Tables calcula respuestas exactas sobre tablas, lo que evita la aritmética aproximada del modelo en informes financieros o métricas operativas.
- Desarrollo de software en entorno aislado: el kit Rust offline permite compilar y probar código en la misma máquina que ejecuta el modelo, sin conexión a Internet, en escenarios de auditoría o entornos clasificados.
- Banco de pruebas para cuantización: al ser un GGUF reproducible con SHA-256 publicado, sirve para comparar calidad de NVFP4 frente a Q8_0 o GPTQ en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento documentados son de cualificación funcional: en una RX 7900 XTX (24 GB), con el binario del motor incluido en la imagen y el mismo archivo de modelo, se sirvió con contexto de 65.536 tokens ocupando 20,6 GB de memoria de tarjeta tras la carga; se respondieron 3 de 3 preguntas de texto y se atendieron prompts de hasta 55.096 tokens. No se informan latencias, tokens por segundo ni puntuaciones en MMLU, HumanEval, GSM8K u otros conjuntos.

## Requisitos de hardware

- VRAM estimada: 20,6 GB en uso tras la carga con contexto de 65.536 tokens (medido en RX 7900 XTX). El archivo GGUF pesa 18,3 GB, por lo que el mínimo práctico ronda los 20 GB de VRAM.
- GPU recomendadas: Radeon RX 7900 XTX (24 GB, RDNA3) es la única configuración probada y documentada. El motor usa Vulkan, por lo que otras GPU con soporte Vulkan podrían funcionar, pero no hay validación publicada.
- Cabe en GPU de consumo: sí, en gama alta con 24 GB o más (RX 7900 XTX). No cabe en tarjetas de 8, 12 o 16 GB con este archivo y contexto.
- Opciones de despliegue: la imagen arranca LexiSuite con LexiEngine (Rust, Vulkan) y LexiPanel como interfaz web; el archivo GGUF es estándar y podría cargarse en otros motores compatibles con GGUF, aunque la información no documenta pruebas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Almacenamiento: lápiz USB de 32 GB o más (imagen escrita de 27,1 GB).
- Arranque seguro: la imagen está firmada con el certificado de desarrollo de LexiSuite; requiere añadir ese certificado a la lista permitida del firmware o arrancar con Secure Boot desactivado.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni benchmarks de Inkling-2-Mini ni de sus alternativas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Formato de distribución |
|---|---|---|---|---|
| Inkling-2-Mini (Thinking Machines Lab) | no disponible (MoE) | no disponible en el modelo base; 65.536 probado en esta imagen | Apache 2.0 | pesos originales no detallados |
| Inkling-2-Mini-8Q-RCO-GPTQ (Wa1k3r) | no disponible | no disponible | Apache 2.0 | GGUF de 18,3 GB con draft head |
| Inkling-2-Mini-LexiSuite-AIO-Image (esta ficha) | no disponible | 65.536 (probado) | Apache 2.0 + licencia LexiSuite | imagen USB de 27,1 GB con GGUF incluido |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés: la metadata declara `language: en`; no hay soporte multilingüe documentado.
- Es una compilación de desarrollo, no una versión cualificada para producción: la propia model card lo indica expresamente.
- La cuantización NVFP4 de los expertos y Q8_0/GPTQ de la atención introduce pérdida de precisión frente al modelo base; no se publican mediciones de esa degradación.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasas de alucinación.
- Licencia dual: el modelo es Apache 2.0, pero LexiSuite exige 100 USD por instancia y año para uso comercial; usar la imagen en producción implica aceptar esa condición.
- Secure Boot: sin añadir el certificado de desarrollo al firmware, la imagen no arranca con Secure Boot activado.
- Hardware validado muy estrecho: solo RX 7900 XTX con Vulkan; no hay garantías en otras GPU ni en CPU.
- El panel web usa un certificado propio; el navegador avisará una vez y hay que verificar la huella mostrada en pantalla.
- Escribir la imagen borra todo el contenido del lápiz USB.
- El tamaño de la imagen (27,1 GB escritos) y la memoria necesaria (más de 20 GB de VRAM) limitan su uso a equipos de gama alta.

## Enlaces

- Hugging Face (esta imagen): https://huggingface.co/Wa1k3r/Inkling-2-Mini-LexiSuite-AIO-Image
- GGUF cuantizado referenciado: https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guía de inicio de LexiSuite: https://lexipanel.com/docs/Getting-Started.html
- Documentación de Secure Boot: https://lexipanel.com/docs/Secure-Boot.html
- Licencia de LexiSuite: https://lexipanel.com/docs/License.html
- Notas de versión de LexiSuite: https://github.com/W61k3r/LexiSuite-Releases/wiki/Release-Notes
