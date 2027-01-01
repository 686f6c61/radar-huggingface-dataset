# zooai/zen-image-edit

## Resumen

Zen Image Edit (`zenlm/zen-image-edit`) es un modelo de difusion de pesos abiertos para edicion de imagenes guiada por instrucciones, integrado en la suite de generacion visual de Zen LM. Lo desarrollan conjuntamente Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (organizacion 501(c)(3)), y la version aqui documentada es la Zoo Labs Foundation Edition, derivada por fine-tuning del checkpoint canonico `zenlm/zen-image-edit` para investigacion abierta y evolucion federada en `zoo.network`.

El modelo se distribuye en formato `diffusers` con pesos `safetensors` y se ejecuta mediante el pipeline `QwenImageEditPlusPipeline`, lo que indica una arquitectura de difusion basada en un backbone de la familia Qwen Image. Los metadatos del Hub reflejan 20.430.401.088 parametros y un tamano de repositorio de 57,7 GB, coherente con pesos de precision alta para un modelo de este tipo.

Su relevancia inmediata es limitada pero clara: se publica bajo licencia Apache-2.0, con una unica tarea (`image-to-image`) y soporte exclusivo de ingles, lo que lo hace apto para pipelines de edicion de imagen en produccion sin restricciones de licencia comercial, siempre que el caso de uso no requiera instrucciones en castellano ni otras lenguas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion sobre backbone de la familia Qwen Image (pipeline `QwenImageEditPlusPipeline`); detalles internos no disponibles |
| Parametros totales | 20.430.401.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (libreria `diffusers`) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como un modelo de difusion para `image-to-image`, cargable mediante la clase de pipeline `QwenImageEditPlusPipeline` de la libreria `diffusers`. El tamaño de pesos (20.430.401.088 parametros, repositorio de 57,7 GB) es consistente con un modelo de difusion de gran tamano, aunque la model card no detalla la composicion del UNet/DiT, el text encoder ni el VAE empleados. No se especifica el regimen de atencion, la resolucion nativa ni el esquema de condicionamiento por instruccion.

En cuanto al entrenamiento, la model card solo indica que `zooai/zen-image-edit` es un fine-tune de `zenlm/zen-image-edit` (`base_model_relation: finetune`), sin datos sobre numero de tokens, composicion del dataset, resoluciones de entrenamiento ni si se aplicaron tecnicas de preferencia (RLHF, DPO) o ajuste por recompensa sobre imagenes. Tampoco hay informacion sobre decodificacion especulativa, destilacion o aceleradores de muestreo.

## Capacidades

- Edicion de imagenes guiada por instrucciones en modo `image-to-image` (entrada imagen + texto, salida imagen modificada).
- Integracion nativa con el ecosistema `diffusers` mediante `QwenImageEditPlusPipeline`.
- Procesamiento exclusivamente en ingles para las instrucciones de edicion.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta generacion de texto, codigo, matematicas, audio o video.
- No consta modo de razonamiento con etiquetas think.
- Capacidad multilingue: no disponible; la model card declara solo `en`.

## Casos de uso

- **Retoque fotografico por lotes en produccion**: el modelo recibe una imagen y una instruccion en ingles (por ejemplo, eliminar un objeto, cambiar el fondo o ajustar iluminacion) y devuelve la imagen editada. Al estar bajo Apache-2.0, puede integrarse en un servicio SaaS sin negociacion de licencia.
- **Pipelines de edicion dentro de una plataforma de diseno**: invocando `QwenImageEditPlusPipeline` desde Python con `diffusers`, se puede exponer un endpoint de edicion asistida donde el usuario escribe la instruccion y el modelo aplica el cambio sobre el lienzo subido.
- **Generacion de variaciones para e-commerce**: a partir de una foto de producto, producir versiones con fondos neutros, ajustes de color o limpieza de artefactos, automatizando el trabajo previo a la publicacion del catalogo.
- **Preprocesado de datasets de vision por computador**: aplicar unificacion de estilo o limpieza controlada sobre imagenes de entrenamiento, manteniendo la fidelidad estructural gracias al modo `image-to-image`.
- **Investigacion abierta y experimentos federados**: al ser una distribucion de la Zoo Labs Foundation para `zoo.network`, encaja en estudios comparativos de edicion guiada por instruccion o en protocolos de evolucion federada de checkpoints.
- **Pruebas de concepto de edicion conversacional**: combinado con un componente externo de traduccion inglesa, sirve para prototipar una interfaz donde el usuario describe cambios sucesivos y el pipeline encadena ediciones sobre la misma imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la model card. Como referencia basada unicamente en el tamano de pesos (20,43 mil millones de parametros y 57,7 GB de repositorio), la inferencia en precision completa exige una GPU con decenas de GB de memoria; no se han publicado cifras de cuantizacion para reducirla.
- **GPU recomendadas**: no disponibles. Por volumen de parametros, el despliegue en precision alta encaja en GPU de centro de datos (A100/H100 con 80 GB) o, como minimo, en tarjetas con memoria suficiente para el checkpoint y los estados de activacion; no hay datos oficiales que confirmen configuraciones concretas.
- **Consumer GPU**: no disponible. Que quepa en tarjetas consumer como RTX 4090 (24 GB) dependeria de cuantizacion o de ejecucion en CPU offload, y no se documenta ninguno de los dos extremos.
- **Opciones de despliegue**: `diffusers` mediante `QwenImageEditPlusPipeline`. No se mencionan vLLM (orientado a modelos de lenguaje), llama.cpp, Ollama ni TGI, que no son las rutas naturales para un modelo de difusion de este tipo.
- **Latencia y throughput**: no disponibles.
- **Descarga**: `hf download zooai/zen-image-edit --local-dir ./zen-image-edit`; el repositorio ocupa 57,7 GB.

## Comparativa con modelos similares

No se han proporcionado alternativas comparables en la informacion disponible. La model card solo referencia el checkpoint canonico del que deriva (`zenlm/zen-image-edit`) y la coleccion `zenlm/zen-image-edit-guided-editing`, sin datos de rendimiento que permitan una comparacion cuantitativa con otros modelos de edicion de imagen. Por tanto, la comparativa con modelos de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- **Idioma**: solo se declara soporte de ingles; las instrucciones en castellano no estan garantizadas y pueden degradar la calidad de la edicion.
- **Alucinacion y fidelidad**: como modelo de difusion, no existe garantia de que el contenido no editado de la imagen original se preserve; puede introducir cambios no solicitados o artefactos.
- **Ausencia de benchmarks**: no hay evidencias publicadas de calidad frente a otras alternativas, lo que obliga a evaluar internamente antes de adoptarlo en produccion.
- **Metadatos incompletos**: no se documentan cuantizaciones, resolucion nativa, contexto de atencion ni regimen de entrenamiento, lo que dificulta estimar costes de despliegue.
- **Trazabilidad de la edicion**: al ser un fine-tune de la Zoo Labs Foundation sobre el checkpoint canonico, conviene verificar que la version usada coincide con la esperada en la cadena de custodia del modelo.
- **Licencia**: Apache-2.0 permite uso comercial, pero incluye obligaciones de atribucion y la inclusion de avisos; revisar `LICENSE` y `NOTICE` antes de distribuir.
- **Caveats de produccion**: la falta de informacion sobre filtros de seguridad o moderacion de contenido no permite asumir protecciones integradas frente a instrucciones dañinas.
- **Estado del repositorio**: 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicacion muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen-image-edit
- Modelo canonico: https://huggingface.co/zenlm/zen-image-edit
- Coleccion de edicion de imagen: https://huggingface.co/collections/zenlm/zen-image-edit-guided-editing
- Arbol de ficheros del modelo: https://huggingface.co/zenlm/zen-image-edit/tree/main
- Sitio del proyecto Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Red de evolucion federada: https://zoo.network
