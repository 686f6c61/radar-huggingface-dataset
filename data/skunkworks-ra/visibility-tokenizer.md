# skunkworks-ra/visibility-tokenizer

## Resumen

Visibility Tokenizer es un encoder congelado (frozen) de nivel de pixel y multi-eje, implementado como un transformer (`V2PixelTransformer`), orientado a la deteccion y marcado de interferencias de radiofrecuencia (RFI flagging) en datos de interferometria de radio. Lo desarrolla el usuario `skunkworks-ra` y se publica en Hugging Face con el pipeline `feature-extraction`. El modelo no es un modelo de lenguaje: opera sobre visibilidades interferometricas, es decir, sobre datos de correlacion procedentes de radiotelescopios, y devuelve representaciones latentes utiles para tareas de clasificacion o enmascarado de senal contaminada.

El interes practico esta en que abstrae el problema a traves de telescopios, bandas, bases de alimentacion (`RR/LL` y `XX/YY`) y regimenes de flujo (calibradores brillantes y fuentes de bajo flujo), de modo que un unico encoder sirve para observaciones heterogeneas. Es un modelo muy pequeno: 1.339.122 parametros totales segun los pesos en safetensors, con una dimension latente de 16 y un `d_model` de 128 repartido en 2 capas y 4 cabezas de atencion.

Dado su tamano y su naturaleza de encoder congelado, no compite con los modelos generativos: su relevancia esta en pipelines de reduccion de datos radioastronomicos donde el coste computacional y la reproducibilidad importan. La informacion publica es escasa (repo de 0.0 GB, sin descargas ni likes, licencia e idiomas no disponibles), por lo que esta ficha se limita a lo declarado en la model card y en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multi-eje de nivel de pixel (`V2PixelTransformer`), encoder congelado |
| Parametros totales | 1.339.122 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `chunk_size=64` (tokens por fragmento); contexto temporal activado (`time_axis=True`) y contexto de ventana espectral (`spw_context=True`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json`; bundle `visibility-tokenizer-v2` |
| Dimension latente | 16 (`d_model=128`, `n_layers=2`, `n_heads=4`) |
| Modo de amplitud | `continuum_ratio` |
| Metadatos de decodificacion | `dec_meta=True`, `min_chan_period=8` |
| MSE de validacion | 0.1307 |
| Libreria | `visibility-tokenizer` |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

La model card describe un transformer de nivel de pixel con procesamiento multi-eje sobre las visibilidades. La configuracion concreta es `d_model=128`, `n_layers=2` y `n_heads=4`, con una dimension latente de 16. El modelo opera con `chunk_size=64`, incorpora el eje temporal (`time_axis=True`), contexto de ventana espectral (`spw_context=True`), metadatos de decodificacion (`dec_meta=True`) y un periodo minimo por canal de 8 (`min_chan_period=8`). El modo de amplitud es `continuum_ratio`, lo que sugiere que la entrada se normaliza como una relacion de continuo antes de proyectarse al espacio latente.

El modelo se distribuye como encoder congelado, es decir, no esta pensado para fine-tuning directo sino como extractor de caracteristicas fijo dentro de un pipeline mayor. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO (lo cual seria inusual en este dominio). Tampoco se detalla que innovaciones tecnicas adicionales incorpora mas alla del diseno multi-eje y del contexto espectral y temporal declarados.

El unico dato cuantitativo de calidad reportado es el MSE de validacion de 0.1307, que sirve como referencia para evaluar la reconstruccion o prediccion sobre el conjunto de validacion del autor, pero sin detalle sobre el split ni la metrica exacta.

## Capacidades

- Extraccion de caracteristicas sobre visibilidades interferometricas con representacion latente de dimension 16.
- Procesamiento multi-telescopio y multi-banda, segun la model card, abarcando bases de alimentacion `RR/LL` y `XX/YY`.
- Manejo de regimenes de flujo diversos: calibradores brillantes y fuentes de bajo flujo.
- Contexto temporal mediante `time_axis=True`, lo que permite modelar dependencias a lo largo de la observacion.
- Contexto de ventana espectral mediante `spw_context=True`, util para correlacionar canales contiguos.
- Soporte de metadatos de decodificacion (`dec_meta=True`), lo que sugiere que el encoder puede condicionarse con informacion auxiliar de la observacion.
- Uso como base congelada para tareas de RFI flagging; no se declaran capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Marcado automatico de RFI en pipelines de reduccion: el comando `vistok flag /path/to/observation.ms --model skunkworks-ra/visibility-tokenizer --out out/run1 --device cuda:0` permite ejecutar el encoder sobre un Measurement Set y generar una salida de flags. Es adecuado por su tamano reducido y su diseno especifico para visibilidades.
- Preprocesado para clasificadores aguas abajo: al ser un encoder congelado, sus representaciones latentes de 16 dimensiones pueden alimentar un clasificador ligero (por ejemplo, una regresion logistica o un MLP pequeno) para decidir si un pixel tiempo-frecuencia esta contaminado.
- Monitorizacion de calidad de datos en radiotelescopios: integrado en un pipeline de ingestion, el modelo puede marcar observaciones problematicas antes de la calibracion, aprovechando su soporte multi-telescopio y multi-banda.
- Analisis de calibradores brillantes: el modelo declara cobertura de regimenes de flujo alto, por lo que puede usarse para detectar contaminacion en observaciones de calibradores donde los enfoques genericos fallan.
- Busqueda de transitorios de bajo flujo: al cubrir fuentes de bajo flujo, puede emplearse como etapa de limpieza previa en estudios de senales debiles, reduciendo falsos positivos por RFI.
- Investigacion reproducible: al publicarse como bundle `visibility-tokenizer-v2` con `config.json` y `model.safetensors`, permite reproducir el preprocesado en entornos PyTorch con `load_bundle`.
- Prototipado en GPU de consumo: con 1.339.122 parametros, el modelo cabe holgadamente en cualquier GPU consumer moderna, lo que facilita experimentacion local sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es el MSE de validacion de 0.1307.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 dado el tamano de 1.339.122 parametros (unos 5.4 MB en pesos puros); el grueso del consumo vendra de los tensores de activacion y del tamano del chunk de entrada, no del modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se puede usar CUDA (`--device cuda:0`) o CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: la libreria propia `visibility-tokenizer` (comando `vistok` y `load_bundle`), con soporte para PyTorch y `cuda:0`. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada modelos comparables de la misma categoria (encoders para RFI flagging en visibilidades interferometricas) con los que establecer una comparacion de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta la composicion del dataset de entrenamiento ni su cobertura real por telescopio, banda o regimen de flujo.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero existe riesgo de falsos positivos y falsos negativos en el marcado de RFI; el MSE de validacion de 0.1307 no permite por si solo estimar la tasa de error de clasificacion.
- Limitaciones de contexto o idioma: el contexto esta acotado por `chunk_size=64`; no es un modelo linguistico, por lo que la fila de idiomas no aplica.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial. Se recomienda contactar con el autor antes de integrarlo en produccion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere un proyecto muy reciente o poco validado por la comunidad.
- Dependencia de la libreria propia: el uso requiere la libreria `visibility-tokenizer`, no disponible en el ecosistema estandar de Hugging Face (`transformers`), lo que anade friccion de integracion.
- Ausencia de datos de entrenamiento: no se documentan tokens, dataset ni proceso de entrenamiento, lo que dificulta evaluar generalizacion fuera de los telescopios y bandas del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skunkworks-ra/visibility-tokenizer
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos) adicionales.
