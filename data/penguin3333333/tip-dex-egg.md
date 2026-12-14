# penguin3333333/TiP-Dex-EGG

## Resumen

TipDex-VTLA es un modelo de visión-lenguaje-acción (VLA) orientado a robótica de manipulación diestra, concretamente a tareas de manejo de objetos frágiles como huevos. Lo desarrolla el grupo tiplab (identificado en el repositorio como penguin3333333 en Hugging Face) y se distribuye como un paquete de inferencia completo que incluye la política base en formato nativo Orbax, los módulos VASE y TACE, un predictor táctil con codificador compartido, tokenizer, parámetros de normalización y ejemplos de replay.

El modelo resuelve el problema de generar secuencias de acciones motoras de 30 pasos a partir de entradas multimodales: tres flujos RGB, un vector de estado de 19 dimensiones y 16 fotogramas de lecturas táctiles crudas del sensor F1 (364 valores uint16 por fotograma). Además de la acción, predice mapas de calor táctiles de 14×26 y expone componentes internos (VASE, TACE y q) para inspección.

Es relevante porque combina percepción visual, estado propioceptivo y señal táctil de alta frecuencia en un único pipeline de inferencia reproducible, con verificación criptográfica de pesos y un servidor HTTP con panel de control. El repositorio ocupa 12,5 GB y la licencia es dual apache-2.0-and-gemma, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con módulos VASE y TACE y predictor táctil de codificador compartido; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada de 16 fotogramas táctiles y 3 flujos RGB; horizonte de predicción de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo Orbax) |
| Idiomas soportados | no disponible (modelo orientado a acción robótica, no a texto) |
| Licencia | apache-2.0-and-gemma (other); ver LICENSE y LICENSE_GEMMA.txt |
| Formato de pesos | Orbax nativo; paquete con manifest.json de verificación SHA-256 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de visión-lenguaje-acción con una política base y dos módulos denominados VASE y TACE, además de un predictor táctil con codificador compartido. El pipeline de inferencia combina tres entradas RGB, un vector de estado de 19 dimensiones y los 16 fotogramas táctiles más recientes del sensor F1 en formato raw364 (364 lecturas uint16 por fotograma).

La salida se compone de una matriz de acciones de 30×13, mapas de calor táctiles de 14×26 y los valores VASE/TACE/q. El módulo TACE corrige únicamente acciones reemplazables aún no comprometidas y vuelve a predecir tras aceptar una actualización. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de secuencias de acción motora de 30 pasos con 13 dimensiones por paso para control robótico.
- Percepción multimodal: tres flujos RGB más estado propioceptivo de 19 dimensiones.
- Procesamiento táctil de alta frecuencia: 16 fotogramas de 364 lecturas uint16 del sensor F1.
- Predicción de mapas de calor táctiles de 14×26 derivados de las lecturas crudas.
- Corrección de acciones en curso mediante el módulo TACE, con repredicción tras cada actualización aceptada.
- Inspección de componentes internos (VASE, TACE, q) a través de panel de control HTTP.
- Verificación de integridad de pesos mediante SHA-256 y manifest.json.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modo de razonamiento explícito.

## Casos de uso

- Manipulación de objetos frágiles: el modelo predice trayectorias de 30 pasos condicionadas por visión y tacto, adecuado para tareas de agarre de precisión donde la señal táctil de 14×26 permite detectar contacto y deslizamiento.
- Replay y validación de políticas: el comando `tipdex replay` reproduce episodios con pesos reales y configuración de paper, útil para auditar el comportamiento antes de desplegar en hardware.
- Servicio de inferencia en bucle cerrado: `tipdex serve` expone un endpoint HTTP en el puerto 8116 con panel de control, apropiado para integrar la política en un stack de control robótico.
- Investigación en fusión viso-táctil: los módulos VASE y TACE accesibles por separado permiten estudiar cómo la corrección de acciones afecta a la predicción táctil.
- Desarrollo de pipelines de agarre con sensor F1: la conversión documentada de raw364 a 14×26 facilita integrar el modelo con el SDK del sensor.
- Docencia y reproducción de resultados: el paquete incluye tokenizer, normalización y ejemplos de replay, lo que permite reproducir la inferencia del paper sin reentrenar.
- Integración en entornos de simulación: la salida estructurada de 30×13 acciones facilita conectar el modelo a simuladores de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las 49 pruebas automáticas y los replays en bucle cerrado verifican funcionalidad de inferencia, no precisión táctil ni tasa de éxito de tareas.

## Requisitos de hardware

- GPU NVIDIA con CUDA 12; el ejemplo oficial usa `CUDA_VISIBLE_DEVICES=0`.
- Entorno Linux con Python 3.11.
- VRAM estimada: no disponible; el paquete completo ocupa 12,5 GB en disco y los pesos están en formato Orbax sin cuantización documentada.
- GPU recomendadas: no disponibles de forma explícita; el requisito declarado es CUDA 12.
- Compatibilidad con GPU de consumo: no confirmada.
- Despliegue: servidor HTTP propio (`tipdex serve`) y CLI (`tipdex verify`, `tipdex replay`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (VLA con fusión táctil) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card advierte explícitamente que las verificaciones no constituyen una evaluación de precisión táctil ni de tasa de éxito de tareas.
- La representación táctil no corresponde a las ocho regiones físicas del sensor: la posición del mapa de calor indica el índice de registro y el valor no representa presión o fuerza calibrada.
- El replay utiliza eventos de confirmación del SDK construidos de forma explícita y no envía comandos al robot; no valida el comportamiento en hardware real.
- Licencia dual apache-2.0-and-gemma: el uso comercial está sujeto a los términos de LICENSE_GEMMA.txt.
- Idiomas soportados no disponibles; el modelo está orientado a acción y no a generación de texto.
- El modelo está especializado en una tarea concreta (manipulación de huevos); la generalización a otros objetos o entornos no está documentada.
- Riesgo de alucinación en el sentido de predicciones táctiles o acciones no verificadas: la model card indica que, sin predicción válida, se adopta e=0.
- No se documentan sesgos, pero tampoco se describe la composición del dataset de entrenamiento.
- Dependencia de versiones fijas: el flujo oficial fija una revisión concreta del repositorio y verifica SHA-256 por archivo.

## Enlaces

- Hugging Face: https://huggingface.co/penguin3333333/TiP-Dex-EGG
- Repositorio oficial de código: https://github.com/tiplab/TipDex-VTLA
- Documentación del método: https://github.com/tiplab/TipDex-VTLA/blob/main/docs/METHOD.md
- Informes de validación: https://github.com/tiplab/TipDex-VTLA/tree/main/validation
- Licencia Gemma: https://huggingface.co/TipDex-VTLA/TipDex-VTLA/blob/main/LICENSE_GEMMA.txt
- Paper (arXiv): 2611.25683
