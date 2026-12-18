# Pixfanthav/Krea-2-Turbo-Kroma

## Resumen

Krea-2-Turbo-Kroma es una conversion del modelo de generacion de imagenes Krea 2 Turbo (desarrollado por Krea) al formato y layout del motor Metheus (anteriormente llamado Kroma), una aplicacion independiente que ejecuta modelos de imagen en la NPU de telefonos con procesador Snapdragon. El repositorio no contiene pesos en un formato estandar de ecosistema (safetensors o GGUF), sino ficheros reorganizados y almacenados en otro formato numerico especifico del motor Metheus, por lo que no esta pensado para cargarse con otras herramientas.

El modelo base es Krea 2 Turbo, un generador de imagenes de la familia Krea 2. La conversion incluye el transformer en fp16 y variantes cuantizadas a 8 y 4 bits (transformer_q8, transformer_q4), ademas de text_encoder, text_encoder_q8, vae y una carpeta extra. El repositorio ocupa 70,7 GB y registra 433 descargas en el momento de la consulta.

Su relevancia practica es acotada: sirve exclusivamente para la app Metheus en dispositivos Snapdragon y no como modelo reutilizable en pipelines convencionales de difusion. La licencia es la Krea 2 Community License, que impone condiciones de uso especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de imagenes (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a modelo de imagen) |
| Tipos de cuantizacion | fp16, 8 bits (q8), 4 bits (q4) |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license |
| Formato de pesos | Formato propietario del motor Metheus (no safetensors ni GGUF) |
| Tamano del repositorio | 70,7 GB |
| Modelo base | krea/Krea-2-Turbo |

## Arquitectura y entrenamiento

La model card no ofrece detalles de arquitectura del modelo base: se limita a describir la conversion. El repositorio se organiza en carpetas: `transformer` (el modelo de imagen en fp16 tal como se distribuye), `transformer_q8` y `transformer_q4` (bloques cuantizados a 8 y 4 bits, compartiendo el resto con fp16), `text_encoder`, `text_encoder_q8`, `vae` y `extra`. Segun el autor, cada fichero fue modificado por Metheus: los pesos se almacenan en otro formato numerico y se reorganizan al layout del motor.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO u otras) del modelo base Krea 2 Turbo. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion concretos.

## Capacidades

- Generacion de imagenes a partir de texto (capacidad heredada del modelo base Krea 2 Turbo, segun la model card).
- Ejecucion en la NPU de telefonos con procesador Snapdragon mediante la app Metheus.
- Seleccion de precision en la pantalla de descarga de la app: fp16, q8 o q4.
- No se documentan capacidades de vision, audio, tool calling, agentes, razonamiento multi-paso ni multilingues.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Generacion de imagenes en movil con Snapdragon: la app Metheus descarga los ficheros del formato elegido (fp16, q8 o q4) y ejecuta el modelo en la NPU del telefono, lo que permite generar imagenes sin depender de la nube.
- Despliegue con restricciones de memoria en dispositivo: la variante q4 reduce el peso de los bloques del transformer frente a fp16, adecuada para telefonos con menos RAM.
- Experimentacion con cuantizacion de modelos de difusion en hardware movil: el repositorio ofrece tres niveles de precision del mismo modelo base para comparar calidad y consumo.
- Integracion en la app Metheus: los ficheros estan en el layout exacto del motor, por lo que el caso de uso principal es alimentar esa aplicacion.
- Pruebas de inferencia local sin conexion: al ejecutarse en la NPU, el modelo puede usarse en escenarios sin acceso a red.
- Evaluacion de la licencia Krea 2 Community en un contexto de aplicacion de terceros: permite analizar las condiciones de uso antes de integrar el modelo en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de telefonos con procesador Snapdragon (segun la model card).
- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en NPU, no en GPU de escritorio.
- GPU recomendadas: no aplica; no se documenta soporte para GPU de escritorio.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: exclusivamente la app Metheus; los ficheros no estan pensados para cargarse con vLLM, llama.cpp, Ollama, TGI ni otras herramientas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Turbo-Kroma | no disponible | no aplica | no disponible | krea-2-community-license | Solo app Metheus (formato propietario) |
| krea/Krea-2-Turbo (base) | no disponible | no aplica | no disponible | krea-2-community-license | Hugging Face, formato estandar |
| Otros modelos de difusion para movil | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de parametros, rendimiento ni licencia de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros estan en un formato y layout propietarios del motor Metheus; no son cargables por otras herramientas de inferencia.
- La model card advierte explicitamente de que los ficheros no estan pensados para cargarse con otro software.
- Metheus es un proyecto independiente, no hecho ni respaldado por los creadores del modelo base.
- La licencia Krea 2 Community License impone condiciones de uso; es necesario revisar LICENSE y NOTICE antes de cualquier uso, incluido el comercial.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base.
- No hay informacion sobre calidad de las variantes cuantizadas q8 y q4 frente a fp16.
- El uso esta restringido al entorno de la app Metheus en dispositivos Snapdragon; no se documenta soporte en otros entornos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pixfanthav/Krea-2-Turbo-Kroma
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- App Metheus (antes Kroma): https://github.com/Pixfanthav/Metheus
- Licencia Krea 2: https://krea.ai/krea-2-licensing
