# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix

## Resumen

Granite-4.2-30b-Tenstorrent-Tensix es una cuantizacion del modelo ibm-granite/granite-4.2-30b realizada por Xylolabs, orientada especificamente a las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El repositorio no contiene un modelo nuevo, sino los pesos del modelo base de IBM reempaquetados en formato BFP4 (block floating point de 4 bits, variante bfloat4_b) para las capas de atencion y MLP, manteniendo el resto en bf16. El paquete resultante ocupa 17,651 GB, frente a los 58,6 GB del repositorio completo.

El modelo hereda las capacidades del Granite 4.2 de 30 mil millones de parametros de IBM, con soporte para doce idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino) y licencia Apache 2.0. La relevancia de esta variante radica en que permite ejecutar un modelo de 30B en hardware de inferencia dedicado de Tenstorrent con una huella de memoria reducida, algo que no es posible con los pesos en bf16 originales en configuraciones de una sola tarjeta.

La cuantizacion emplea la herramienta tensix-bfp-gptq de Xylolabs y se valida mediante una divergencia KL media de 0,09391 frente a la referencia BF16 sobre 16.216 posiciones de texto en ingles y coreano. El autor no ha publicado resultados principales en Blackhole (TT-QuietBox 2) en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base ibm-granite/granite-4.2-30b); no se detalla en la model card |
| Parametros totales | 30 mil millones (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto en bf16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e index.json para el empaquetado Tensix) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento. Se sabe que Granite 4.2 de IBM es un transformer de 30B, pero esta ficha no dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se indica si emplea Mixture of Experts ni decodificacion especulativa.

La innovacion tecnica de este repositorio es el proceso de cuantizacion: las matrices de atencion y MLP se almacenan en formato bfloat4_b (BFP4), un esquema de block floating point que comparte exponente por bloque y reduce el peso de los tensores a 4 bits. El resto de pesos permanece en bf16. El autor proporciona scripts (pack_tensix.py y verify_grid.py) para empaquetar las matrices en tensores ttnn y verificar la ida y vuelta de los valores empaquetados en dispositivo Tensix. La validacion de calidad se realiza mediante divergencia KL contra la salida BF16, con un limite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto en doce idiomas, incluyendo espanol, aleman, frances, japones, coreano y chino.
- Aplicacion de plantilla de chat (chat template) para conversaciones multi-turno.
- Inferencia en NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante ttnn y tt-metal.
- Ejecucion tambien en transformers estandar con dtype bfloat16 y device_map auto.
- Capacidades especificas del modelo base (razonamiento, codigo, matematicas, tool calling) no documentadas en esta model card; se heredan del modelo base pero no se detallan aqui.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para ejecutarse en NPU Wormhole y Blackhole mediante ttnn, lo que permite aprovechar aceleradores dedicados en lugar de GPU convencionales.
- Inferencia de un modelo de 30B en memoria reducida: los 17,651 GB del paquete BFP4 permiten alojar el modelo en configuraciones de memoria mas ajustadas que los 58,6 GB del repositorio completo.
- Servicio multilingue de generacion de texto: al cubrir doce idiomas, puede emplearse en atencion al cliente o generacion de contenido para mercados con idiomas como japones, coreano o arabe.
- Prototipado e investigacion en cuantizacion: los scripts de empaquetado y verificacion permiten estudiar el impacto de BFP4 en la calidad de salida mediante la metrica KL.
- Evaluacion comparativa de calidad de cuantizacion: la metrica de divergencia KL frente a BF16 y Q4_K_M facilita comparar esta variante con otras cuantizaciones del mismo modelo base.
- Integracion en pipelines de transformers: el ejemplo de la model card muestra que el modelo puede cargarse con AutoModelForCausalLM para pruebas rapidas antes de desplegarlo en Tensix.
- Validacion en dispositivo: verify_grid.py con la opcion --device permite comprobar la integridad de los pesos empaquetados directamente en la NPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (BFP4) | 17,651 GB |
| Divergencia KL media vs BF16 | 0,09391 |
| Posiciones evaluadas para KL | 16.216 (WikiText-2 test y Wikipedia en coreano, texto plano y con chat template) |
| Limite de KL aceptado | 1,5 veces la referencia Q4_K_M |
| Resultado principal en Blackhole (TT-QuietBox 2) | no disponible (se remite a BENCHMARKS.md) |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 17,651 GB para los pesos empaquetados en BFP4; la carga en transformers con dtype bfloat16 requiere mas memoria, no cuantificada en la model card.
- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole (incluida TT-QuietBox 2).
- GPU consumer: no se documenta soporte ni requisitos para GPU consumer en la informacion disponible.
- Opciones de despliegue: ttnn/tt-metal sobre Tensix; transformers con AutoModelForCausalLM (dtype bfloat16, device_map auto) para ejecucion convencional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-Tenstorrent-Tensix | 30B | no disponible | BFP4 + bf16 (safetensors) | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| ibm-granite/granite-4.2-30b | 30B | no disponible | bf16 (safetensors) | Apache 2.0 | GPU convencional |
| Cuantizacion Q4_K_M (referencia citada) | 30B | no disponible | Q4_K_M | Apache 2.0 (heredada) | GPU/CPU |

La comparativa se limita al modelo base y a la referencia Q4_K_M mencionada en la model card; no se dispone de datos de rendimiento de tareas para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia respecto a BF16 (KL media de 0,09391); puede degradar la calidad en tareas sensibles a precision numerica.
- No hay resultados de benchmarks de tareas publicados, por lo que el impacto real en rendimiento downstream no esta cuantificado.
- No hay resultados principales en Blackhole (TT-QuietBox 2); el soporte en esa plataforma esta pendiente de validacion publica.
- El modelo esta disenado para hardware Tensix; su uso en GPU convencional requiere cargar los pesos en bfloat16, con mayor consumo de memoria.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de contexto o idioma especificas en la model card.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE por los cambios introducidos por Xylolabs.
- El repositorio fue renombrado el 2026-11-27 desde granite-4.2-30b-Tenstorrent-Tensix-BFP4; las rutas antiguas pueden no funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio de codigo (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix/blob/main/LICENSE
