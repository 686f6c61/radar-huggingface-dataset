# Pixfanthav/FLUX.2-klein-4B-Kroma

## Resumen

FLUX.2-klein-4B-Kroma es una conversión de los pesos de FLUX.2 [klein] 4B de Black Forest Labs realizada por el desarrollador independiente Pixfanthav para la aplicación Metheus (anteriormente Kroma), un motor de inferencia de modelos de imagen que se ejecuta sobre la NPU de teléfonos con procesador Snapdragon. No es un modelo nuevo ni un fine-tuning creativo: es una redistribución de los pesos del modelo base con otro formato numérico y reorganizados en el layout propio del motor.

El interés de este repositorio es logístico más que algorítmico. Permite que la app Metheus descargue y ejecute un modelo de generación de imagen de 4.000 millones de parámetros en hardware móvil sin que el usuario tenga que convertir los pesos por su cuenta. El repositorio ocupa 26,9 GB e incluye el transformer en fp16, variantes cuantizadas a 8 y 4 bits de los bloques del transformer, el text encoder (también en fp16 y q8), el VAE y una carpeta extra.

La licencia declarada es Apache 2.0, heredada del modelo base. Cualquier uso fuera de la aplicación Metheus requiere revisar el formato de los ficheros, ya que el autor advierte explícitamente de que no están pensados para cargarse en otro software.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion de imagen, base FLUX.2 klein 4B) |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | fp16, q8 (8 bits), q4 (4 bits) para bloques del transformer; q8 para el text encoder |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio del motor Metheus (no safetensors ni GGUF estandar); carpetas transformer, transformer_q8, transformer_q4, text_encoder, text_encoder_q8, vae, extra |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base FLUX.2 klein 4B en la informacion proporcionada. Por el nombre y el ecosistema (Black Forest Labs, FLUX) cabe esperar un modelo de difusion para generacion de imagenes condicionado por texto, con un text encoder y un VAE, pero la model card de este repositorio no detalla capas, tipo de atencion ni esquema de difusion.

Tampoco hay datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo etapas de RLHF o DPO. Lo unico que documenta el autor es el proceso de conversion: los pesos se almacenan en otro formato numerico y se reorganizan en el layout del motor Metheus. El transformer se conserva en fp16 tal como lo distribuye el modelo base, y se ofrecen variantes q8 y q4 de sus bloques; el resto de componentes se comparten con la version fp16.

## Capacidades

- Generacion de imagenes a partir de texto (capacidad inferida del modelo base FLUX.2 klein 4B; la model card no la describe en detalle).
- Ejecucion sobre la NPU de telefonos Snapdragon mediante la aplicacion Metheus.
- Descarga gestionada por la propia app: el usuario elige el formato (fp16, q8 o q4) en la pantalla de descarga.
- Soporte de cuantizacion a 8 y 4 bits para reducir el espacio de almacenamiento y la memoria necesaria en el dispositivo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues; el modelo es de imagen, no de texto.

## Casos de uso

- Generacion de imagenes en movil sin conexion: la app Metheus descarga los ficheros y ejecuta el transformer sobre la NPU del Snapdragon, de modo que el usuario puede crear imagenes sin enviar datos a un servidor.
- Prototipado de un motor de inferencia en NPU: desarrolladores que quieran probar el rendimiento de FLUX.2 klein 4B en hardware movil pueden usar estos pesos ya convertidos al layout de Metheus en lugar de escribir su propio conversor.
- Evaluacion de cuantizacion en dispositivo: al ofrecer fp16, q8 y q4 del transformer, el repositorio permite comparar calidad de imagen frente a ahorro de memoria en el mismo telefono.
- Integracion en la app Metheus: es el caso de uso principal declarado; los ficheros estan pensados para que la app los descargue automaticamente.
- Estudio de formatos de pesos alternativos: sirve como referencia de como se reorganizan los pesos de un modelo de difusion para un motor con layout propio.
- Distribucion de modelos de imagen en entornos con poco ancho de banda: las variantes q4 y q8 reducen el tamano de descarga frente al fp16 completo, algo relevante en movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no disponible de forma explicita. El repositorio completo ocupa 26,9 GB, pero la app descarga solo el formato elegido (fp16, q8 o q4), por lo que el espacio en dispositivo es menor que el total del repo.
- GPU recomendadas: no aplica; el destino declarado es la NPU de telefonos Snapdragon.
- Cabe en GPU consumer: no disponible; el autor indica que los ficheros no estan pensados para cargarse en otro software distinto de Metheus.
- Opciones de despliegue: aplicacion Metheus (https://github.com/Pixfanthav/Metheus). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-Kroma (este) | 4B | no disponible | Apache 2.0 | Hugging Face, formato Metheus | Conversion para NPU Snapdragon |
| black-forest-labs/FLUX.2-klein-4B | 4B | no disponible | no disponible en la informacion | Hugging Face | Modelo base original |
| Otras conversiones para movil | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Los ficheros estan en el layout del motor Metheus y no estan pensados para cargarse en otro software; usarlos fuera de la app requiere adaptar el cargador.
- Todos los ficheros fueron modificados por el autor (otro formato numerico y reordenacion), por lo que no son intercambiables con los del modelo base.
- Metheus es un proyecto independiente y no esta respaldado por los creadores del modelo base.
- La model card no documenta sesgos, riesgo de alucinacion, limitaciones de idioma ni calidad de las variantes cuantizadas.
- Aunque la licencia es Apache 2.0, el uso comercial fuera de Metheus exige revisar LICENSE y NOTICE del repositorio.
- El repositorio tiene 171 descargas y 0 likes en el momento de la consulta; es un proyecto pequeno y sin validacion externa conocida.
- No hay informacion sobre requisitos minimos de memoria en el dispositivo ni sobre el rendimiento real en NPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pixfanthav/FLUX.2-klein-4B-Kroma
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Aplicacion Metheus: https://github.com/Pixfanthav/Metheus
- Perfil del autor: https://huggingface.co/Pixfanthav
