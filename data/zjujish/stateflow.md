# zjuJish/StateFlow

## Resumen

StateFlow es un modelo de generacion de video autoregresiva image-to-video desarrollado por zjuJish, afinado a partir del modelo base tencent/HY-WorldPlay (arquitectura transformer autoregresiva de 8B, referida como HY 8B). Su proposito principal es la sintesis de video condicionada por una imagen inicial y una trayectoria de camara, con control explicito de movimiento de camara y memoria espacio-temporal para mantener coherencia entre fotogramas a lo largo de secuencias largas.

La innovacion tecnica destacada es un mecanismo de seleccion de memoria espacio-temporal ("spatiotemporal memory") con un banco de memoria antiguo (old-bank) de ocho fotogramas y doce latentes de contexto reciente, que conserva las posiciones temporales originales y aplica umbrales de posicion y rotacion para decidir que recuerdos retener. El paquete publicado contiene unicamente los pesos del transformer en BF16 (8.557.933.856 parametros); el VAE y los codificadores de texto son dependencias separadas.

Es relevante porque ofrece una receta reproducible de generacion de video autoregresiva con control de camara a 576 x 320 y 16 FPS, con codigo de inferencia y de entrenamiento publicados, aunque su adopcion esta condicionada por la licencia comunitaria de Tencent HY-WorldPlay y por la ausencia de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de video (HY 8B), con mecanismo de memoria espacio-temporal |
| Parametros totales | 8.557.933.856 (aprox. 8,56 B), solo transformer |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en tokens; el contexto de inferencia usa 12 latentes recientes mas 8 fotogramas de banco de memoria antiguo |
| Tipos de cuantizacion | BF16 (pesos publicados); el perfil de referencia usa modelo y codificadores de texto en BF16 y VAE en FP32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-worldplay-community (Tencent HY-WorldPlay Community License Agreement) |
| Formato de pesos | safetensors (diffusion_pytorch_model.safetensors), libreria diffusers |

## Arquitectura y entrenamiento

StateFlow se construye sobre tencent/HY-WorldPlay, un transformer autoregresivo de video de aproximadamente 8B de parametros. El modelo genera video de forma autoregresiva condicionado por una imagen inicial (image-to-video), un prompt de texto y una trayectoria de camara, con parametros de camara y accion integrados en los propios pesos del transformer.

El componente diferencial es el selector de memoria espacio-temporal: en cada paso se combinan ocho fotogramas del banco de memoria antiguo con doce latentes de contexto reciente, reteniendo sus posiciones temporales originales. La seleccion aplica un umbral y un suelo de traslacion de 1e-6/1e-6 y de rotacion de 1e-3/1e-3 radianes, con calibracion basada en pares de camara del banco antiguo separados por un chunk de cuatro latentes, sembrado por tiempo mas temprano y desempate determinista. El codigo de entrenamiento publico comparte este selector. Los pesos se convierten del estado original de entrenamiento en FP32 a BF16 mediante la misma conversion en CPU que usa el cargador de inferencia de referencia. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de video image-to-video autoregresiva a partir de una imagen de condicionamiento.
- Control de camara explicito mediante trayectorias de camara suministradas en el manifiesto de entrada (parametros de camara/accion incluidos en los pesos).
- Memoria espacio-temporal para mantener coherencia temporal en secuencias de video largas.
- Condicionamiento por prompt de texto y prompt negativo (el prompt negativo de referencia viene incluido en el perfil).
- Generacion controlada por semilla y longitud de salida configurable por entrada.
- Perfil de inferencia por defecto a 576 x 320 y 16 FPS, con constantes de calibracion de FPS.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento; las etiquetas think no aparecen en la informacion disponible.

## Casos de uso

- Prototipado de video generativo con control de camara: el modelo acepta una imagen inicial y una trayectoria de camara en el manifiesto, lo que permite generar tomas con movimiento de camara especifico para previsualizacion de escenas o storyboards.
- Investigacion en generacion de video autoregresiva: el selector de memoria espacio-temporal y el codigo de entrenamiento publico permiten reproducir y estudiar estrategias de memoria en modelos de video de 8B.
- Extension de video a partir de un fotograma: la naturaleza autoregresiva y la memoria de contexto reciente (12 latentes) mas banco antiguo (8 fotogramas) facilitan continuar secuencias manteniendo coherencia temporal.
- Generacion de clips cortos para contenido de baja resolucion: el perfil por defecto (576 x 320, 16 FPS) es adecuado para borradores y pruebas de concepto antes de un render de mayor calidad.
- Evaluacion comparativa de estrategias de memoria: con umbrales de traslacion y rotacion configurables y calibracion de FPS, se pueden hacer experimentos controlados sobre retencion de memoria.
- Integracion en pipelines de investigacion con diffusers: los pesos en safetensors y la configuracion compatible con diffusers permiten cargar el transformer dentro de flujos existentes, siempre que se aporten el VAE y los codificadores de texto como dependencias separadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8,56 B de parametros en BF16, los pesos del transformer ocupan aproximadamente 17,1 GB (tamano del repo), a lo que hay que sumar el VAE en FP32 y los codificadores de texto en BF16, ambos dependencias separadas.
- GPU recomendadas: no se especifican modelos concretos; el perfil de referencia asume modelo y codificadores de texto residentes en GPU en BF16, VAE en FP32 y TF32 desactivado.
- Cabe en GPU de consumo: no disponible; por el volumen de pesos en BF16 (aprox. 17 GB solo el transformer) no es esperable que quepa en GPU de consumo de 16 GB o menos sin cuantizacion adicional, que no se documenta.
- Opciones de despliegue: inferencia mediante el repositorio de codigo de StateFlow con torchrun (un proceso por nodo en el ejemplo) y carga de pesos compatibles con diffusers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a este pipeline de video).
- Latencia y throughput estimados: no disponibles; el perfil de referencia usa 20 pasos, guidance 3 y shift 3, con context-timestep 14.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StateFlow (zjuJish) | 8,56 B (transformer) | 12 latentes recientes + 8 fotogramas de banco antiguo | Sin benchmarks publicados | tencent-hy-worldplay-community | Hugging Face (zjuJish/StateFlow), 0 descargas |
| tencent/HY-WorldPlay (modelo base) | no disponible en la informacion | no disponible | no disponible | tencent-hy-worldplay-community | Hugging Face (modelo base referenciado) |
| Alternativas de image-to-video de codigo abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- Licencia restrictiva: se distribuye bajo la Tencent HY-WorldPlay Community License Agreement, con obligaciones de atribucion (NOTICE y THIRD_PARTY_NOTICES.md); es necesario revisar los terminos antes de cualquier uso comercial.
- El paquete contiene solo el transformer; sin el VAE y los codificadores de texto (dependencias separadas) el modelo no es funcional por si solo.
- No hay resultados de benchmarks publicados, por lo que no se puede evaluar su calidad frente a alternativas con datos objetivos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad; al ser un modelo de generacion de video, existe riesgo de contenido no deseado o poco fiel al prompt.
- Riesgo de alucinacion visual y deriva temporal en secuencias largas: la coherencia depende del selector de memoria y de los umbrales de posicion y rotacion, que son parametros sensibles.
- Resolucion y FPS limitados en el perfil de referencia (576 x 320, 16 FPS); no se documenta soporte para resoluciones mayores.
- Idiomas soportados no disponibles; el condicionamiento por texto depende del codificador de texto externo.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El perfil de referencia requiere TF32 desactivado y configuraciones especificas de memoria; desviarse de ellas puede alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/zjuJish/StateFlow
- Modelo base: https://huggingface.co/tencent/HY-WorldPlay
- Repositorio de codigo de StateFlow: no disponible como URL en la informacion proporcionada (se menciona un repositorio de codigo con inference.py y guia de pesos)
- Paper: no disponible
- Blog o demo: no disponible
