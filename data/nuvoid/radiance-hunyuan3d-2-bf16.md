# nuvoid/radiance-hunyuan3d-2-bf16

## Resumen

`nuvoid/radiance-hunyuan3d-2-bf16` es un contenedor en formato RAD2 (Radiance) del modelo de generacion de formas 3D Hunyuan3D-2 de Tencent, concretamente del componente `hunyuan3d-dit-v2-0`. El modelo toma una imagen como entrada y produce una malla glTF con textura, resolviendo el problema de reconstruccion y generacion de geometria 3D a partir de una unica fotografia. La conversion la ha realizado el usuario `nuvoid` de forma independiente, sin afiliacion con Tencent, empaquetando los pesos en un unico fichero `.rad` de 4,59 GiB para ser servido por el motor de inferencia Radiance bajo la arquitectura `hunyuan3d2`.

El modelo subyacente es un diffusion transformer (DiT) de aproximadamente 2,2 mil millones de parametros, segun se desprende del aviso de la propia model card ("the model is 2.2B") que justifica que la arquitectura rechace tensor parallelism mayor que 1. El interes de esta ficha radica en que documenta un caso de redistribucion de un modelo 3D bajo una licencia comunitaria con restricciones territoriales severas, lo que condiciona por completo su uso en produccion en Espana y en la Union Europea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) para generacion de formas 3D; arquitectura de runtime `hunyuan3d2` en Radiance |
| Parametros totales | ~2,2B (segun la model card: "the model is 2.2B") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion 3D, no de texto) |
| Tipos de cuantizacion | bf16 (unico formato publicado en este repo) |
| Idiomas soportados | no disponible (entrada imagen, salida malla 3D) |
| Licencia | Tencent Hunyuan 3D 2.0 Community License |
| Formato de pesos | RAD2 (`.rad`), 4.933.812.224 bytes |

## Arquitectura y entrenamiento

El componente empaquetado corresponde a `hunyuan3d-dit-v2-0`, un diffusion transformer de aproximadamente 2,2B de parametros que genera una representacion de forma 3D condicionada por una imagen. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO; estos datos deben consultarse en la documentacion upstream de Tencent. La conversion se realizo con la herramienta `rad-convert` de la imagen `stilldeadcode/radiance:2.9.0` y una receta propia (`hunyuan3d-2-bf16.recipe`), en unos 33 segundos sobre CPU, partiendo de `config.yaml` y `model.fp16.safetensors` del repositorio `tencent/Hunyuan3D-2`.

Un detalle tecnico relevante es que la arquitectura `hunyuan3d2` del motor Radiance rechaza tensor parallelism mayor que 1, por lo que el despliegue queda restringido a una sola GPU por instancia. El fichero publicado tiene un sha256 documentado (`8fe50c2ba41e85da6edd5fb4c52e84363bbe9a5931d87134d3bddb7b202a849b`), lo que permite verificar integridad en despliegues.

## Capacidades

- Generacion de malla 3D texturizada (glTF binario) a partir de una imagen de entrada.
- El pipeline declarado en Hugging Face es `text-to-3d`, aunque la model card describe explicitamente el flujo "one picture in, a textured glTF mesh out" (image-to-3d).
- Salida en `model/gltf-binary` mediante el endpoint `POST /generate` del servidor Radiance.
- Integracion con el nodo `RadianceShape` de ComfyUI-Radiance.
- Soporte de despliegue en flotas con `fleet.yaml` (prioridad, TTL, tensor parallelism).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento: es un modelo generativo 3D especializado.

## Casos de uso

- Prototipado rapido de assets 3D para videojuegos: a partir de un concept art o una fotografia de referencia se obtiene una malla glTF texturizada en aproximadamente 16 segundos, suficiente para iterar sobre variantes de un prop antes de pasar a modelado manual.
- Catalogos de producto en comercio electronico: generar vistas 3D navegables de articulos a partir de una unica fotografia de catalogo, siempre que el despliegue se realice fuera de las jurisdicciones excluidas por la licencia.
- Efectos visuales y previsualizacion en cine o publicidad: obtener geometria base para previsualizaciones de plano antes de la fase de modelado de alta fidelidad.
- Generacion de activos para entornos de realidad aumentada: producir mallas ligeras (el ejemplo documentado ronda las 341.460 caras) aptas para visores moviles.
- Herramientas de diseno asistido en ComfyUI: el nodo `RadianceShape` permite encadenar la generacion 3D dentro de flujos de trabajo de imagen ya existentes.
- Investigacion en generacion 3D: servir como baseline reproducible (sha256 fijado, receta de conversion documentada) para comparar metodos de image-to-3D.
- Despliegue en infraestructura AMD: el ejemplo medido sobre 2x AMD R9700 con 5,18 GiB de VRAM ocupada en una tarjeta y carga inicial de 1,9 segundos lo hace viable en flotas con GPU AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es operativa: carga inicial de 1,9 segundos, 5,18 GiB de VRAM reclamados en una tarjeta AMD R9700 y aproximadamente 16 segundos para generar una malla de 170.732 vertices y 341.460 caras a partir de una imagen de bola y cono.

## Requisitos de hardware

- VRAM estimada: 5,18 GiB medidos en una AMD R9700 para el ejemplo documentado; el fichero de pesos ocupa 4,59 GiB en bf16.
- GPU recomendadas: el unico dato empirico es AMD Radeon R9700. No hay mediciones publicadas sobre A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: por el consumo de VRAM medido (algo mas de 5 GiB), cabe en tarjetas consumer con 8 GB o mas, aunque no hay pruebas publicadas en RTX 3060, RTX 4060 o RTX 4090.
- Restriccion de paralelismo: la arquitectura `hunyuan3d2` rechaza `tp > 1`, por lo que no se puede repartir entre varias GPU.
- Opciones de despliegue: servidor Radiance (endpoint `POST /generate`, configuracion via `fleet.yaml`), nodo `RadianceShape` de ComfyUI-Radiance y la imagen `stilldeadcode/radiance:2.9.0` para conversion. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: ~16 s por malla en el ejemplo medido; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuvoid/radiance-hunyuan3d-2-bf16 | ~2,2B | Imagen | glTF texturizado | Tencent Hunyuan 3D 2.0 Community License | Radiance (RAD2) |
| tencent/Hunyuan3D-2 (upstream) | ~2,2B (componente DiT v2-0) | Imagen | Malla 3D | Tencent Hunyuan 3D 2.0 Community License | Safetensors, ecosistema Python |
| Otros modelos image-to-3D open source | no disponible | Imagen | Malla 3D | no disponible | no disponible |

La comparativa se limita al modelo upstream, ya que la informacion disponible no incluye datos verificables de alternativas como TripoSR, InstantMesh o Stable Fast 3D. Frente al upstream, esta version no anade capacidades nuevas: solo cambia el formato de empaquetado (RAD2) y el motor de servicio (Radiance).

## Limitaciones y advertencias

- Restriccion territorial de la licencia: la distribucion solo se permite en el "Territory: worldwide, excluding the European Union, United Kingdom and South Korea". Esto excluye explicitamente Espana, por lo que el uso o la redistribucion desde la UE queda fuera de los terminos de la licencia comunitaria.
- Uso comercial: por encima de 1 millon de usuarios activos mensuales se requiere una licencia adicional de Tencent.
- Obligaciones de redistribucion: hay que incluir una copia del acuerdo, avisos prominentes de cambios y el fichero `NOTICE.txt`.
- Sin afiliacion: Tencent no respalda esta conversion; el autor `nuvoid` la ha realizado de forma independiente.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria del artefacto.
- Unico formato publicado: solo bf16 en RAD2; no hay versiones cuantizadas ni safetensors en este repo, lo que ata el uso al motor Radiance.
- Sin datos de sesgo, alucinacion geometrica ni evaluacion cualitativa de las mallas generadas.
- La salida es una malla de calidad de prototipo (el ejemplo documentado tiene 341.460 caras); no se documenta retopologia ni UVs listas para produccion.
- No se especifican idiomas ni capacidades de texto: el pipeline `text-to-3d` declarado no esta respaldado por la descripcion de la model card, que solo documenta entrada por imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nuvoid/radiance-hunyuan3d-2-bf16
- Modelo upstream: https://huggingface.co/tencent/Hunyuan3D-2
- Licencia: https://huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE
- Imagen de conversion: `stilldeadcode/radiance:2.9.0`
- Nodo ComfyUI: ComfyUI-Radiance (`RadianceShape`)
