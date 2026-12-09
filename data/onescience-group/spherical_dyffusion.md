# OneScience-Group/Spherical_DYffusion

## Resumen

Spherical DYffusion es un método de emulación probabilística de un modelo climático global (FV3GFS) desarrollado por Salva Ruhling Cachay y colaboradores, y empaquetado en este repositorio por OneScience-Group. El enfoque combina un operador neuronal esférico de Fourier (SFNO) para modelar la dinámica sobre la esfera terrestre con el marco DYffusion, que emplea un interpolador y un pronosticador en un esquema de entrenamiento en dos etapas para generar conjuntos probabilísticos de simulaciones climáticas.

El repositorio de Hugging Face no contiene los pesos del modelo a escala del artículo, sino una implementación local compacta que preserva los contratos de tensores y de datos del proyecto original para pruebas de humo (smoke testing). Es decir, sirve para validar pipelines de entrenamiento, inferencia y visualización con datos sintéticos de 37 canales sobre una rejilla global, así como para comprobar el protocolo de variables NetCDF de FV3GFS.

Su relevancia actual reside en el creciente interés por los emuladores de modelos climáticos basados en aprendizaje profundo, que permiten sustituir simulaciones numéricas costosas por aproximaciones neuronales rápidas. Este paquete facilita a desarrolladores e investigadores probar la infraestructura de datos y el flujo de trabajo antes de escalar al modelo completo descrito en el artículo arXiv:2406.14798. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SFNO (spherical Fourier neural operator) combinado con DYffusion (interpolador + pronosticador en dos etapas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre secuencias temporales de rejilla global) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y metadatos; no es un modelo linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (.pt: model_bak.pt, last.pt); pesos FV3GFS-compatibles pendientes de publicacion en weight/ |

## Arquitectura y entrenamiento

La arquitectura del metodo original emplea un operador neuronal esférico de Fourier (SFNO) para capturar la dinamica sobre la esfera, junto con el marco DYffusion, que separa el aprendizaje en un interpolador (que aprende transiciones temporales entre estados) y un pronosticador (que genera predicciones probabilisticas). El entrenamiento se realiza en dos etapas, tal como describe el articulo de referencia. Esta implementacion local, sin embargo, no reproduce el entrenamiento a escala del paper: parte de inicializacion aleatoria y utiliza un fixture NPZ propio (`data/data/virtual_fv3gfs.npz`) para el pipeline de entrenamiento.

Los datos de referencia son FV3GFS, con 37 variables de protocolo que incluyen presion superficial, temperatura superficial, ocho niveles verticales de temperatura, agua total y componentes del viento, ademas de `DSWRFtoa`, `HGTsfc` y `ocean_fraction`. El repositorio no proporciona el numero de tokens ni la composicion detallada del dataset de entrenamiento original, ni confirma el uso de RLHF o DPO (no aplicables a este tipo de modelo). El entrenamiento distribuido se soporta mediante `torchrun` con PyTorch DistributedDataParallel.

## Capacidades

- Emulacion probabilistica de un modelo climatico global (FV3GFS) mediante conjuntos de simulaciones.
- Modelado de dinamica esferica mediante SFNO, adecuado para campos sobre rejilla global.
- Generacion de predicciones probabilisticas con el interpolador y el pronosticador de DYffusion.
- Validacion de protocolos de datos NetCDF: variables, dimensiones espaciales y marcos temporales consecutivos.
- Entrenamiento e inferencia con datos sinteticos de 37 canales para pruebas de humo.
- Soporte de entrenamiento multi-GPU con PyTorch DistributedDataParallel via `torchrun`.
- Evaluacion y visualizacion con diagnosticos por variable y globales, con resumenes legibles por maquina.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Validacion de pipelines locales: permite comprobar el flujo completo de entrenamiento, inferencia y visualizacion con datos sinteticos de 37 canales antes de invertir en datos reales o en computo a gran escala.
- Verificacion de protocolos FV3GFS: sirve para validar que los ficheros NetCDF contienen las variables, dimensiones espaciales y marcos temporales consecutivos esperados por el ecosistema de emulacion climatico.
- Pruebas de integracion en entornos OneCode o ModelScope: el paquete independiente se puede descargar y ejecutar en el pipeline local compacto para comprobar la compatibilidad del entorno.
- Entrenamiento distribuido en clusteres: con `torchrun --nproc_per_node=8` se puede validar la escalabilidad del codigo en multiples GPU o DCU antes de lanzar entrenamientos reales.
- Evaluacion de diagnostico climatico: el script `result.py` genera paneles de diagnostico y metricas por variable, util para comparar configuraciones o depurar el comportamiento del modelo.
- Desarrollo de emuladores climaticos: como base de codigo para investigadores que quieran extender la implementacion compacta hacia la escala del articulo, reutilizando los contratos de tensores y datos.
- Docencia y formacion: el flujo sintetico permite demostrar conceptos de emulacion probabilistica y operadores esfericos sin necesidad de datos climaticos reales ni grandes recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica explicitamente que no reclama reproducir la configuracion de entrenamiento ni las metricas a escala del articulo.

## Requisitos de hardware

- GPU o DCU recomendadas para entrenamiento e inferencia; la CPU solo es viable para importacion y verificacion de conectividad a pequena escala.
- Usuarios de DCU deben instalar DTK 25.04.2 o superior (o la version recomendada por OneScience para su cluster).
- Entorno Python 3.11 con dependencias `onescience[earth-gpu]` o `onescience[earth-dcu]`.
- Entrenamiento multi-GPU soportado con `torchrun` y PyTorch DistributedDataParallel (ejemplo con 8 procesos).
- No se especifican requisitos de VRAM, GPU concretas (A100, H100, RTX 4090) ni latencia o throughput estimados: no disponible.
- Opciones de despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`, `scripts/local_pipeline.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de emulacion climatica (por ejemplo, otros emuladores basados en SFNO o en difusion) que permitan una comparacion rigurosa de parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Este repositorio es una implementacion local compacta para pruebas de humo; no reproduce el entrenamiento ni las metricas a escala del articulo.
- Los pesos FV3GFS-compatibles aun no estan publicados: el directorio `weight/` esta vacio y los ficheros se subiran "pronto", segun la model card.
- El entrenamiento parte de inicializacion aleatoria y usa un fixture NPZ propio, por lo que las predicciones no tienen validez cientifica sin un entrenamiento real.
- Los datos sinteticos generados por `scripts/fake_data.py` son solo para comprobaciones de protocolo, no para evaluacion climatica.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni agentes; las expectativas de uso deben limitarse a emulacion climatica.
- Idioma declarado: solo ingles en la documentacion; no hay soporte multilingue relevante.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza la validez de los resultados de esta implementacion compacta.
- Riesgo de confusion: el nombre del repositorio puede sugerir un modelo listo para produccion, cuando en realidad es un paquete de validacion de pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/Spherical_DYffusion
- Articulo (arXiv): https://arxiv.org/abs/2406.14798
- Repositorio principal OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio de skills OneScience en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio principal OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills OneScience en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode (demo online): https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
