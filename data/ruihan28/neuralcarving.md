# Ruihan28/NeuralCarving

## Resumen

NeuralCarving D16_MS es un conjunto de pesos preentrenados (checkpoints) para NeuralCarving, un sistema de generacion y edicion de mapas de normales controlable sobre activos 3D existentes. Lo desarrollan Ruihan Gao, Peiye Zhuang, Jun-Yan Zhu, Tinghui Zhou y Kangle Deng, y se publica como material de investigacion asociado al codigo NeuralCarving v1.0.0. No es un modelo de lenguaje ni un generador de imagenes RGB: es un componente de un pipeline de texturizado 3D que predice latentes de normales para una malla dada.

El bundle contiene exclusivamente dos payloads: un DiT de normales (paso 16000) y un VAE V2 de normales con encoder y decoder (paso 3000), junto con sus configuraciones de carga y metadatos de normalizacion. El DiT opera sobre latentes dispersos de 32 canales condicionados por latentes de forma/PBR y caracteristicas de imagen, y el VAE codifica y decodifica una representacion de normales de seis canales sobre el soporte disperso existente.

Es relevante porque aborda una tarea concreta y poco cubierta: refinar el detalle de normales en activos low-poly y permitir edicion de normales por partes sin alterar la geometria de entrada, exportando GLB texturizados. El repositorio ocupa 5,9 GB y la licencia de los pesos es MIT, aunque el runtime completo depende de componentes con restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de normales + VAE V2 de normales (encoder/decoder) sobre representacion latente dispersa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen sin conversion ni cuantizacion |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | MIT para los pesos; dependencias upstream con terminos propios |
| Formato de pesos | checkpoints propios del proyecto (no safetensors ni GGUF; no es un repo AutoModel/from_pretrained) |

## Arquitectura y entrenamiento

La arquitectura combina un diffusion transformer (DiT) que predice latentes de normales dispersos de 32 canales, condicionado por latentes de forma y PBR junto con caracteristicas de imagen, y un VAE V2 que codifica y decodifica la representacion de normales de seis canales sobre el soporte disperso de la malla. La representacion de normales es un residual respecto a las normales de sombreado base, no un RGB absoluto; el decoder no debe reinterpretarse como mapas de normales en espacio tangente directamente visualizables.

El checkpoint publicado corresponde al paso 16000 del DiT de normales y al paso 3000 del VAE, con configuraciones de arquitectura y arrays de media/desviacion para normalizacion. No se incluye estado del optimizador, logs de entrenamiento, dataset, pesos preentrenados upstream ni checkpoints anteriores. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos no estan disponibles. El pipeline depende de TRELLIS.2, DINOv3 y RMBG, que deben obtenerse por separado bajo sus propias licencias.

## Capacidades

- Generacion de texturas de normales controlable para activos 3D existentes, condicionada por geometria, latentes de forma/PBR y caracteristicas de imagen.
- Edicion de normales por partes (part-based normal editing) con seleccion explicita de partes y entradas de aplicacion.
- Refinamiento de detalle de normales en mallas low-poly sin modificar la geometria de entrada.
- Bake de mapas de normales en espacio tangente y exportacion de GLB texturizados bajo el contrato validado del codigo.
- Codificacion y decodificacion de la representacion de normales de seis canales mediante el VAE emparejado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural; no es un modelo conversacional.
- Capacidades multilingues: no aplica; la etiqueta de idioma es en pero el modelo no procesa texto.

## Casos de uso

- Refinamiento de activos low-poly en produccion de videojuegos: el modelo anade detalle de normales sobre mallas de baja densidad preservando la geometria original, lo que permite mantener el rendimiento del motor sin reesculpir el modelo.
- Edicion de normales por partes en flujos de arte 3D: un artista selecciona una parte de la malla y aplica cambios de normales sin rehacer el asset completo, usando el encoder y las entradas de seleccion del pipeline.
- Pipeline de texturizado automatizado por lotes: integrado en el codigo NeuralCarving, procesa mallas con normales autoria y metadatos de camara para generar GLB texturizados de forma reproducible.
- Investigacion en generacion de texturas controlable: sirve como checkpoint de referencia para reproducir y comparar experimentos de normal-texture generation con el codigo v1.0.0.
- Prototipado de assets para entornos de realidad aumentada o virtual: la exportacion a GLB con mapas de normales en espacio tangente facilita la integracion en visores y motores que consumen glTF.
- Evaluacion de modelos de difusion sobre representaciones 3D dispersas: el par DiT+VAE permite estudiar la equivalencia forward del VAE y el comportamiento del DiT en el fixture calibrado.
- Docencia y experimentacion en graficos por computador: el bundle permite ejecutar los flujos de inferencia, edicion y refinamiento documentados en el quickstart con un runtime conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta validacion cualitativa y de equivalencia: la carga estricta autenticada y la inferencia, edicion y refinamiento sobre entradas fijas pasaron en el runtime documentado; la comparacion exacta de fresh-render de la malla Plate sigue en estado FAIL con una adjudicacion de variacion de renderer aprobada y limitada al fixture. La equivalencia forward del VAE se acepta solo para el fixture calibrado y la equivalencia backward es provisional (P1).

## Requisitos de hardware

- VRAM estimada para inferencia: no establecida por esta release; el entorno probado usa una RTX A6000 de 48 GB.
- GPU recomendadas: RTX A6000 (48 GB) es la unica configuracion validada; otras plataformas y la VRAM minima no estan establecidas.
- Cabe en GPU consumer: no confirmado; el runtime probado requiere 48 GB y dependencias nativas (nvdiffrast, CuMesh/FlexGEMM, FlashAttention, o-voxel modificado).
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI; se ejecuta mediante el codigo NeuralCarving v1.0.0 con sus adaptadores nativos y el loader del proyecto.
- Entorno probado: Linux x86_64, Python 3.10, Torch 2.6 con CUDA 12.4, Pillow-SIMD 9.5.0.post2 y Blender 4.5.1 LTS con su configuracion OCIO.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralCarving D16_MS | DiT + VAE para normales 3D | no disponible | no aplica | MIT (pesos) | Hugging Face, requiere codigo v1.0.0 |
| TRELLIS.2 | Generacion 3D (dependencia upstream) | no disponible | no aplica | terminos propios del proveedor | acceso separado |
| DINOv3 | Vision backbone (dependencia upstream) | no disponible | no aplica | terminos propios, requiere acceso | acceso separado |
| RMBG | Segmentacion de fondo (dependencia upstream) | no disponible | no aplica | terminos propios, requiere acceso | acceso separado |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un pipeline de generacion autonomo: requiere el codigo NeuralCarving v1.0.0, adaptadores nativos y dependencias upstream obtenidas por separado.
- El runtime completo no es una configuracion de despliegue comercial sin restricciones: nvdiffrast y la dependencia cubvh de CuMesh imponen restricciones de investigacion y evaluacion no comercial.
- DINOv3 y RMBG exigen sus propios terminos de acceso y licencia y no se redistribuyen con estos pesos.
- La comparacion exacta de fresh-render de la malla Plate sigue en FAIL; el fresh rendering y el autotuning nativo pueden variar entre runtimes.
- La equivalencia backward del VAE es provisional y no se reclama equivalencia estricta de gradientes ni de entrenamiento de larga duracion.
- No se validaron el entrenamiento completo con DDP, la reanudacion del optimizador, la regeneracion del dataset de produccion ni la evaluacion completa de la cohorte del paper.
- Los pesos no incluyen estado del optimizador, por lo que no permiten reanudar un entrenamiento de forma exacta.
- Riesgo de sesgos y alucinacion: no documentado en la informacion disponible; al operar sobre activos 3D, la calidad depende de la geometria y las normales de entrada.
- El usuario debe tener derechos sobre los activos de entrada; los avisos de Microsoft y de terceros deben conservarse.
- La representacion de normales es un residual respecto a las normales base; interpretar los canales del decoder como RGB absoluto produce resultados incorrectos.

## Enlaces

- Hugging Face: https://huggingface.co/Ruihan28/NeuralCarving
- Codigo: https://github.com/RuihanGao/NeuralCarving
- Proyecto: https://ruihangao.github.io/NeuralCarving/
- Guia de instalacion: https://github.com/RuihanGao/NeuralCarving/blob/v1.0.0/docs/INSTALL.md
- Configuracion del loader de modelos: https://github.com/RuihanGao/NeuralCarving/blob/v1.0.0/docs/MODEL_ACQUISITION.md
- Quickstart: https://github.com/RuihanGao/NeuralCarving/blob/v1.0.0/docs/QUICKSTART.md
- Requisitos de artefactos upstream: https://github.com/RuihanGao/NeuralCarving/blob/v1.0.0/docs/ARTIFACTS.md
- Paper: no disponible (la model card no reclama enlace a arXiv en esta etapa)
