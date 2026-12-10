# OneScience-Group/DeePMD

## Resumen

DeePMD es un ecosistema de modelos de dinámica molecular de potencial profundo (Deep Potential Molecular Dynamics) orientado al entrenamiento de potenciales interatómicos de aprendizaje automático para sistemas atómicos. Lo desarrolla OneScience-Group y se apoya en la implementación de referencia DeepMD-kit, con puntos de entrada de entrenamiento mínimos y ejecutables sobre backends de PyTorch y TensorFlow.

A diferencia de un modelo de lenguaje, DeePMD no procesa texto: aprende la relación entre configuraciones atómicas (posiciones y tipos de átomos) y magnitudes físicas como la energía del sistema y las fuerzas sobre cada átomo. Esto permite sustituir cálculos de primeros principios (DFT) por evaluaciones de red neuronal mucho más rápidas en simulaciones de dinámica molecular, manteniendo una precisión cercana a la del método de referencia.

El repositorio es fundamentalmente un paquete de entrenamiento y ejemplos: no incluye pesos preentrenados ni datos de entrenamiento empaquetados, sino scripts, configuraciones de ejemplo (sistema de agua) y utilidades de instalación. Es relevante para grupos de investigación en ciencia de materiales y química computacional que necesiten un flujo reproducible de entrenamiento de potenciales en clústeres con GPU o aceleradores DCU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda para potenciales interatómicos (Deep Potential, DeepMD-kit); backends PyTorch y TensorFlow |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre configuraciones atómicas, no sobre secuencias de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (documentación y model card) |
| Licencia | LGPL-3.0 |
| Formato de pesos | no disponible (el repositorio no incluye pesos entrenados; el entrenamiento se ejecuta con `dp --pt train`) |

## Arquitectura y entrenamiento

DeePMD emplea una red neuronal profunda que describe el entorno local de cada átomo mediante descriptores construidos a partir de simetrías (el ejemplo incluido usa la configuración `se_e2_a`, típica de DeepMD-kit). La red predice la energía total del sistema y, por derivación analítica respecto a las coordenadas, las fuerzas atómicas. El entrenamiento se lanza con la interfaz `dp` de DeepMD-kit sobre el backend PyTorch (`dp --pt train input_torch.json`), y el ecosistema menciona también soporte de TensorFlow.

Los datos de entrenamiento no se incluyen en el repositorio: deben descargarse por separado desde el dataset `OneScience-Group/DeePMD` (por ejemplo, el conjunto de agua en `data/DeePMD/water/data_0..3/`). El formato esperado es el de datos NumPy de DeepMD, y la configuración permite sustituir la ruta `systems` por datos propios. No se documentan en la información disponible el número de tokens, la composición del dataset, ni si se aplicaron fases de RLHF o DPO (conceptos, por otra parte, propios de modelos de lenguaje y no de potenciales interatómicos). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal, ajenas al dominio del modelo.

## Capacidades

- Predicción de energía y fuerzas para sistemas atómicos y moleculares a partir de configuraciones atómicas.
- Entrenamiento de potenciales interatómicos de aprendizaje automático con DeepMD-kit sobre PyTorch (y TensorFlow según la model card).
- Ejecución de dinámica molecular con los potenciales entrenados.
- Entrenamiento distribuido en múltiples GPU mediante scripts SLURM (`submit_4card.sh`, `submit_8card.sh`).
- Soporte de aceleradores DCU con DTK 25.04.2 o superior.
- Verificación de entorno e instalación mediante `dp_install.sh`.
- Migración a datos propios en formato NumPy de DeepMD modificando la ruta `systems`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje; no dispone de modo thinking, visión ni audio.

## Casos de uso

- Entrenamiento de potenciales para agua: usar la configuración `demo/water_se_e2_a_pt/input_torch.json` con el dataset de agua descargado para obtener un potencial de referencia del sistema H2O, útil como punto de partida y validación del pipeline.
- Simulación de materiales a escala atomística: entrenar potenciales sobre datos DFT propios y emplearlos en dinámica molecular para explorar propiedades termodinámicas y estructurales con un coste computacional muy inferior al de primeros principios.
- Entrenamiento en clústeres HPC: lanzar trabajos multi-GPU con los scripts SLURM incluidos (`submit_4card.sh`, `submit_8card.sh`) para escalar el entrenamiento a sistemas de mayor tamaño.
- Despliegue en infraestructura DCU: aprovechar el soporte de DTK para entrenar en aceleradores nacionales o de laboratorio, instalando el extra `onescience[matchem-dcu]`.
- Validación de entorno y CI: ejecutar `dp_install.sh` y entrenamientos de conectividad con CPU sobre datos pequeños para comprobar que la instalación de DeepMD-kit funciona antes de lanzar campañas largas.
- Adaptación a nuevos sistemas químicos: sustituir la ruta `systems` por datos NumPy de DeepMD propios para entrenar potenciales de otros materiales o moléculas sin cambiar el código.
- Docencia y reproducibilidad: emplear el ejemplo de agua como caso mínimo reproducible para enseñar flujos de trabajo de potenciales de aprendizaje automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Se recomienda GPU o DCU para el entrenamiento; la CPU solo es adecuada para comprobaciones de instalación y pruebas de conectividad con datos pequeños, con entrenamiento completo muy lento.
- Para DCU se requiere DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster en uso).
- Entorno GPU: Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12` y `gxx_linux-64=12`, instalando `onescience[matchem-gpu]`.
- Entorno DCU: Python 3.11 e instalación de `onescience[matchem-dcu]`.
- No se especifican modelos de GPU concretos (A100, H100, RTX 4090) ni VRAM estimada en la información disponible.
- Opciones de despliegue: DeepMD-kit instalado vía `dp_install.sh`, con ejecución mediante el comando `dp`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros potenciales interatómicos de aprendizaje automático (por ejemplo, otras variantes de DeepMD-kit o frameworks alternativos), ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no incluye pesos entrenados: es necesario ejecutar el procedimiento de entrenamiento para obtener un modelo utilizable.
- Los datos de entrenamiento no están empaquetados; deben descargarse por separado desde el dataset `OneScience-Group/DeePMD`.
- La calidad del potencial depende críticamente de la cobertura y precisión de los datos DFT de entrenamiento; un potencial entrenado para un sistema (por ejemplo, agua) no es transferible sin reentrenamiento a otros sistemas.
- Riesgo de extrapolación fuera de la distribución de entrenamiento: las predicciones de energía y fuerzas pueden degradarse en configuraciones atómicas no representadas en los datos.
- La licencia LGPL-3.0 impone obligaciones de copyleft sobre la biblioteca; conviene revisar las condiciones antes de integrarla en productos propietarios. La model card remite a la licencia del proyecto upstream DeepMD-kit.
- El modelo está documentado en inglés; no se declaran capacidades multilingües.
- No se detallan sesgos, límites de contexto ni métricas de error en la información disponible.
- Para uso en producción se recomienda validar los potenciales entrenados contra cálculos de referencia antes de sustituir simulaciones de primeros principios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/DeePMD
- Dataset en Hugging Face: https://huggingface.co/datasets/OneScience-Group/DeePMD
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno online OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
- Implementación de referencia DeepMD-kit: no disponible (la model card la menciona sin enlace directo)
