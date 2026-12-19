# otiek/HumanOrbit

## Resumen

HumanOrbit es un adaptador LoRA para el modelo de generacion de video a partir de imagen Wan 2.1 (variante I2V de 14.000 millones de parametros en resolucion 480P), desarrollado por el usuario otiek. Su funcion concreta es generar un video de orbita de 360 grados alrededor de una persona a partir de una unica imagen de entrada, un caso de uso muy especifico dentro de la generacion de video.

El repositorio contiene unicamente los pesos del adaptador LoRA (0,6 GB), no el modelo base completo: para utilizarlo es necesario descargar por separado Wan-AI/Wan2.1-I2V-14B-480P. La relevancia de esta pieza es acotada pero clara para quien necesite rotaciones consistentes de sujetos humanos sin disponer de captura multivista real, un problema habitual en pipelines de reconstruccion 3D, creacion de avatares o previsualizacion de personajes.

El proyecto es muy reciente (creado en diciembre de 2026), con cero descargas y un solo "like" en el momento de redactar esta ficha, y no declara licencia ni idiomas soportados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan 2.1 I2V (modelo base de difusion para video) |
| Parametros totales | No disponible para el adaptador; el modelo base Wan2.1-I2V-14B tiene 14.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el modelo base Wan 2.1 es multimodal texto-imagen-video) |
| Licencia | No disponible en los metadatos del repositorio |
| Formato de pesos | No disponible (el repo pesa 0,6 GB, coherente con un adaptador LoRA) |

## Arquitectura y entrenamiento

HumanOrbit es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre Wan-AI/Wan2.1-I2V-14B-480P, el modelo de generacion de video imagen-a-video de Wan 2.1 con 14.000 millones de parametros y resolucion de 480P. La tags del repositorio confirman la arquitectura ("wan", "lora") y la tarea ("image-to-video"), y el propio autor indica que el adaptador produce una orbita de 360 grados de una persona a partir de una sola imagen.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de pasos, el rango del LoRA, la composicion de los datos ni si se emplearon tecnicas de refuerzo o ajuste preferencial. Tampoco hay datos sobre innovaciones tecnicas especificas del adaptador mas alla de su proposito funcional. El autor enlaza un paper en arXiv (2602.24148v1) y un repositorio de GitHub, que son las fuentes donde deberia consultarse el detalle metodologico.

## Capacidades

- Generacion de video imagen-a-video: convierte una unica imagen de una persona en un video con movimiento de camara orbital de 360 grados alrededor del sujeto.
- Consistencia de identidad: al ser un LoRA especializado en orbitas humanas, el objetivo es mantener la apariencia del sujeto a lo largo de la rotacion.
- Hereda las capacidades del modelo base Wan 2.1 I2V en cuanto a generacion de video condicionada por imagen, aunque el adaptador esta entrenado para la tarea especifica de orbita.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, que no aplican a un modelo de generacion de video.
- No se documenta modo de pensamiento, vision adicional ni audio.

## Casos de uso

- Creacion de avatares 3D a partir de una foto: generar una secuencia orbital de 360 grados de una persona facilita la reconstruccion o el texturizado de un avatar, ya que aporta vistas que una sola imagen no contiene.
- Previsualizacion de personajes en produccion audiovisual: estudiar como se ve un personaje desde todos los angulos antes de rodar o animar, usando una imagen de referencia como punto de partida.
- Generacion de contenido para redes sociales: producir clips de rotacion alrededor de una persona para publicaciones, con una sola foto como entrada.
- Prototipado en videojuegos: obtener vistas de un personaje para fichas de personaje o menus de seleccion sin sesion de fotografia multivista.
- Herramientas de fotografia y e-commerce: mostrar un producto o una persona desde varios angulos en un video corto a partir de una imagen existente.
- Investigacion en generacion de video: servir como caso de estudio de LoRA especializados en movimientos de camara concretos sobre modelos de difusion de video de gran tamano.
- Demostraciones tecnicas: el autor incluye un video de demostracion de orbita de cuerpo completo, util como referencia de lo que el adaptador produce.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB, pero la inferencia requiere cargar el modelo base Wan2.1-I2V-14B-480P, de 14.000 millones de parametros.
- VRAM estimada para el modelo base en precision completa: no disponible; para un modelo de 14B en difusion de video se requiere tipicamente hardware de gama alta, aunque no hay datos oficiales en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base, cabria esperar GPUs de datacenter (A100, H100) o consumer de gama alta con cuantizacion, pero no se confirma.
- Opciones de despliegue: no disponible; el modelo base Wan 2.1 se distribuye a traves de Hugging Face y su propio repositorio, pero no se documentan integraciones concretas con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HumanOrbit (LoRA sobre Wan 2.1 I2V 14B) | Adaptador sobre base de 14B | No disponible | No disponible | No disponible | Hugging Face (0 descargas) |
| Wan-AI/Wan2.1-I2V-14B-480P | 14B | No disponible | No disponible | No disponible en esta ficha | Hugging Face (modelo base) |
| Otros LoRA de orbita para Wan 2.1 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria; la unica referencia solida es el modelo base Wan2.1-I2V-14B-480P sobre el que se aplica el adaptador.

## Limitaciones y advertencias

- Licencia no declarada en los metadatos del repositorio: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base Wan2.1-I2V-14B-480P y la del propio adaptador antes de usarlo en produccion.
- Repositorio sin traccion: cero descargas y un solo "like" en el momento de la ficha, lo que implica ausencia de validacion comunitaria.
- Dependencia del modelo base: el adaptador no funciona por si solo; requiere descargar y ejecutar Wan2.1-I2V-14B-480P, con los requisitos de hardware asociados.
- Ambito muy restringido: esta entrenado para orbitas de 360 grados de personas; no se documenta su comportamiento en otros sujetos u otros movimientos de camara.
- Riesgo de artefactos y alucinacion visual: como todo modelo de difusion de video, puede generar deformaciones anatomicas, parpadeo temporal o inconsistencias de identidad durante la rotacion; no hay evaluaciones publicadas que lo cuantifiquen.
- Sin informacion sobre sesgos: no se documentan sesgos demograficos ni limitaciones por tipo de persona, iluminacion o fondo.
- Sin datos de idiomas ni de resolucion distinta de 480P.

## Enlaces

- Hugging Face: https://huggingface.co/otiek/HumanOrbit
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P
- Paper: https://arxiv.org/html/2602.24148v1
- GitHub: https://github.com/otiek/HumanOrbit
- Video de demostracion: https://cdn-uploads.huggingface.co/production/uploads/68770fae5b2f4f706da4e720/PuPqP_TxUtkODgafgq16b.mp4
