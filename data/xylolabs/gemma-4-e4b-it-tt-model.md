# Xylolabs/gemma-4-E4B-it-tt-model

## Resumen

Xylolabs/gemma-4-E4B-it-tt-model es un paquete de despliegue optimizado para servir el modelo conversacional google/gemma-4-E4B-it sobre hardware Tenstorrent Blackhole. No se trata de un modelo nuevo, sino de una conversión y empaquetado de los pesos del modelo base en formato bfp8 (*block floating point* de 8 bits) para ejecutarlo en un chip Blackhole mediante el ecosistema tt-model-manager y tensix-runner. Lo publica Xylolabs, un proyecto comunitario independiente sin afiliación con Tenstorrent Inc.

El paquete resuelve un problema concreto de despliegue: ejecutar un modelo de chat de la familia Gemma 4 de aproximadamente 4 mil millones de parámetros (nomenclatura E4B) en un acelerador de inferencia dedicado, con un flujo de instalación reproducible (TT-NN 0.83.0, SFPI 7.96.0) y un servidor HTTP en el puerto 20000. Es relevante ahora porque permite evaluar y servir modelos abiertos de Google en silicio alternativo a las GPU, lo que interesa a equipos que buscan despliegues de bajo consumo o fuera de la cadena CUDA.

El repositorio se creó el 20 de diciembre de 2026 y se actualizó el 22 de diciembre de 2026. Registra 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto muy reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (hereda la de google/gemma-4-E4B-it) |
| Parametros totales | No disponible (nomenclatura E4B del modelo base, cifra exacta no publicada en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfp8 (*block floating point* de 8 bits), empaquetado en `bfp8-packed` |
| Idiomas soportados | No disponible (el campo de idiomas no esta presente en los metadatos) |
| Licencia | Apache-2.0 (tanto el codigo del bundle como los pesos) |
| Formato de pesos | Checkpoint bfp8-packed para Tenstorrent; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna del modelo base: no indica si google/gemma-4-E4B-it es un transformer denso, un MoE o un modelo hibrido, ni desglosa parametros totales frente a activos. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF, DPO o similares. Cualquier afirmacion sobre estos puntos seria especulativa y no se recoge aqui.

El aporte tecnico especifico de este repositorio es la conversion de los pesos a representacion bfp8 agrupada en bloques (`bfp8-packed/`), tomada del repositorio hermano Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix en el commit `bf3441b7c57c`. Esa cuantizacion reduce el ancho de cada peso a 8 bits con una escala compartida por bloque, lo que encaja con la unidad matricial Tensix del chip Blackhole. La ejecucion corre sobre tensix-runner y tensix-kernels, con versiones fijadas en `install.sh`, y el servidor utiliza la plantilla de chat de Gemma para renderizar las conversaciones.

## Capacidades

- Generacion de texto conversacional de un solo turno de respuesta por peticion: el endpoint acepta mensajes de texto y genera una respuesta cada vez.
- Aplicacion de la plantilla de chat de Gemma para estructurar los mensajes de usuario, sistema y asistente.
- Razonamiento aritmetico basico en el ejemplo de verificacion incluido por el autor ("What is 17 * 24?").
- Verificacion de despliegue mediante `tt-model check --no-tools`, lo que permite comprobar la inferencia sin herramientas externas.
- Capacidades de vision, audio, tool calling nativo, agentes o modo de razonamiento extendido: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un chip Blackhole: el paquete arranca con `tt-model serve --port 20000` y expone un endpoint de chat, adecuado para prototipos de asistente en entornos con un unico acelerador Tenstorrent y sin GPU.
- Pruebas de portabilidad de modelos Gemini/Gemma fuera de CUDA: permite comparar el comportamiento de gemma-4-E4B-it frente a su ejecucion en GPU con la misma plantilla de chat, aislando diferencias atribuibles al backend.
- Validacion de cuantizacion bfp8 en produccion: el flujo `tt-model pull ... --with-weights` y `tt-model check` sirve para medir la degradacion de calidad frente a los pesos originales antes de adoptar bfp8 en otros modelos.
- Educacion y demostraciones de hardware alternativo: el instalador fija TT-NN 0.83.0 y SFPI 7.96.0, lo que da un entorno reproducible para talleres sobre aceleradores Tensix.
- Inferencia de bajo coste para cargas de texto ligeras: al ser un modelo de escala 4B y una sola peticion simultanea, encaja en tareas internas de resumen, reescritura o clasificacion por lotes donde el throughput no es critico.
- Integracion en pipelines con `tt-model-manager`: el endpoint HTTP del puerto 20000 puede consumirse desde scripts de automatizacion o un servicio intermedio, siempre que se respete la restriccion de una respuesta cada vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Acelerador: un chip Tenstorrent Blackhole (referenciado en las etiquetas como `p150` y `quietbox2`). No se indica soporte para Wormhole ni para GPU.
- VRAM o memoria del dispositivo: no disponible. El autor no publica cifras de huella de memoria del checkpoint bfp8.
- CPU y sistema operativo: x86-64 Linux.
- Software: TT-NN 0.83.0 y SFPI 7.96.0, instalados por `install.sh`; ademas tt-model-manager, tensix-runner y tensix-kernels en commits fijados.
- Despliegue: `tt-model pull Xylolabs/gemma-4-E4B-it-tt-model --with-weights` seguido de `tt-model serve Xylolabs/gemma-4-E4B-it-tt-model --port 20000`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Concurrencia: una respuesta cada vez (servicio secuencial), por lo que el throughput efectivo esta limitado a una generacion activa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Naturaleza | Hardware objetivo | Cuantizacion | Licencia | Valoraciones | Descargas |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-tt-model | Paquete de despliegue del modelo base | 1 chip Tenstorrent Blackhole | bfp8-packed | Apache-2.0 | 0 | 0 |
| google/gemma-4-E4B-it | Modelo base ajustado para instrucciones | GPU o CPU genericas | No especificada | No disponible en la informacion | No disponible | No disponible |
| Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix | Repositorio de origen de los pesos bfp8 | Tenstorrent Tensix | bfp8-packed | No disponible en la informacion | No disponible | No disponible |

No hay datos de benchmarks que permitan comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- Dependencia de hardware propietario: requiere un chip Blackhole y x86-64 Linux; no es ejecutable en GPU convencional con este formato de pesos.
- Versionado estricto: las versiones de TT-NN (0.83.0), SFPI (7.96.0) y los commits de tensix-runner y tensix-kernels estan fijados; actualizar sin revisar puede romper la ejecucion.
- Servicio secuencial: el endpoint genera una sola respuesta a la vez, lo que descarta escenarios de alta concurrencia.
- Riesgo de alucinacion: no se documenta ningun procedimiento de mitigacion ni evaluacion de fidelidad en la ficha; aplica el riesgo habitual de un modelo de 4B sin datos de benchmarks publicados.
- Idiomas: el campo de idiomas no figura en los metadatos, por lo que el soporte multilingue no esta verificado.
- Licencia: el bundle y los pesos se declaran Apache-2.0, pero la licencia del modelo base google/gemma-4-E4B-it no aparece en la informacion proporcionada; conviene verificar la compatibilidad antes de un uso comercial.
- Madurez: 0 descargas y 0 likes, publicacion de hace dos dias; sin validacion externa conocida.
- Marcas: el proyecto es comunitario e independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de dicha empresa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de pesos de origen: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Tenstorrent-Tensix/tree/bf3441b7c57c9be35f4f87e34b40f342d30931e2/bfp8-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (recursos graficos): https://github.com/XylolabsInc/tensix-bfp-gptq
