# zenlm/zen6-nano-4b-mlx

## Resumen

Zen 6 Nano 4B MLX 4-bit es una distribucion cuantizada en formato MLX del modelo de lenguaje Zen 6 Nano 4B, publicada por zenlm (con creditos a Hanzo AI, Inc. y Zoo Labs Foundation). El modelo esta orientado a generacion de texto conversacional y despliegue en entornos edge o Apple Silicon, ya que el formato MLX esta pensado para ejecucion eficiente en el framework de machine learning de Apple. El repositorio ocupa 5,2 GB y contiene dos shards safetensors de 3.275.506.816 bytes en total, con 1.236 tensores indexados.

La configuracion declara 32 capas, un tamano de hidden de 2.560 y una longitud de contexto de 262.144 posiciones. La cuantizacion por defecto en MLX es de 4 bits con grupos de 64. El modelo se distribuye bajo licencia Apache-2.0 y soporta ingles, chino y capacidades multilingues segun las etiquetas del repositorio.

Su relevancia actual radica en ser una opcion abierta con contexto muy largo (262.144 tokens) y licencia permisiva Apache-2.0, empaquetada especificamente para MLX, lo que facilita su ejecucion en equipos con Apple Silicon y su integracion en aplicaciones de escritorio o edge con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag `qwen3_5`, 32 capas, hidden size 2.560) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no se debe inferir del tamano de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 posiciones |
| Tipos de cuantizacion | 4 bits con grupos de 64 (configuracion MLX por defecto); existe build ternario GGUF separado (Zen 6 Mini 4B) |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (2 shards, 3.275.506.816 bytes); build alternativo en GGUF ternario |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer con 32 capas, hidden size de 2.560 y una ventana de contexto de 262.144 posiciones, segun el archivo de configuracion del repositorio. La etiqueta de arquitectura `qwen3_5` sugiere una base derivada de la familia Qwen 3.5, aunque la model card no detalla los cambios internos respecto a esa arquitectura base. Los pesos se distribuyen en formato MLX safetensors cuantizados a 4 bits en grupos de 64, lo que reduce el espacio de memoria respecto a los pesos en precision completa.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card hace referencia a un registro de procedencia de datos (`eval_receipts/data_provenance.json`) que describe las entradas publicadas, pero su contenido no se ha incluido en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card indica que la certificacion entre formatos emparejados ("paired-format certification") permanece sin verificar.

## Capacidades

- Generacion de texto conversacional y multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y generacion de codigo: no se documentan capacidades especificas en la model card, por lo que no se puede confirmar.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: ingles, chino y multilingue segun las etiquetas del repositorio.
- Contexto muy largo: ventana declarada de 262.144 posiciones, adecuada para documentos extensos.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el formato MLX y la cuantizacion 4-bit permiten ejecutar el modelo en un Mac sin GPU dedicada, usando la plantilla de chat incluida para conversaciones multi-turno.
- Procesamiento de documentos extensos: con 262.144 posiciones de contexto, el modelo puede resumir, analizar o responder preguntas sobre contratos, informes o libros completos sin trocear el texto.
- Generacion de texto bilingue ingles-chino: util para aplicaciones de traduccion, atencion al cliente o redaccion en mercados que requieren ambos idiomas.
- Prototipado rapido en entornos edge: su licencia Apache-2.0 y los pesos abiertos permiten integrarlo en aplicaciones de escritorio o dispositivos de memoria limitada sin restricciones comerciales.
- Analisis de registros y transcripciones largas: la ventana de contexto larga permite cargar logs o transcripciones completas para extraer resumenes y acciones.
- Evaluacion e investigacion reproducibles: el repositorio incluye digests SHA256 y la opcion de fijar una revision concreta, lo que facilita replicar resultados en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 5,2 GB, con dos shards que suman 3.275.506.816 bytes de pesos cuantizados a 4 bits; no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros sin verificar.
- GPU recomendadas: el formato MLX esta optimizado para Apple Silicon (chips de la serie M); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU consumer: no se ha publicado informacion que lo confirme; el uso previsto es MLX sobre Apple Silicon con memoria unificada.
- Opciones de despliegue: libreria MLX (formato nativo del repositorio); existe un build ternario GGUF separado (Zen 6 Mini 4B) para despliegue mediante llama.cpp u otros runners GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria con datos verificables. La model card menciona como referencia el build ternario GGUF de la misma familia (Zen 6 Mini 4B), que comparte base pero requiere sus propios requisitos de cualificacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 6 Nano 4B MLX 4-bit | no disponible | 262.144 | no disponible | Apache-2.0 | Hugging Face (zenlm) |
| Zen 6 Mini 4B (GGUF ternario) | no disponible | no disponible | no disponible | no disponible | Hugging Face (zenlm) |
| Alternativas de otra familia | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- La certificacion entre formatos emparejados permanece sin verificar segun la model card.
- No se documentan datos de entrenamiento, sesgos, ni evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Capacidades de tool calling y agentes no documentadas; no asumir su disponibilidad en produccion.
- Licencia Apache-2.0 permisiva para uso comercial, con atribucion segun el archivo NOTICE.
- El formato MLX es especifico de Apple Silicon; el despliegue en otros entornos requiere el build GGUF alternativo o una conversion propia.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6-nano-4b-mlx
- Build ternario GGUF (Zen 6 Mini 4B): https://huggingface.co/zenlm/zen6-nano-4b
- Licencia: https://huggingface.co/zenlm/zen6-nano-4b-mlx/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-nano-4b-mlx/raw/main/NOTICE
- Checksums SHA256: https://huggingface.co/zenlm/zen6-nano-4b-mlx/raw/main/SHA256SUMS
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Antje Worring (CEO): https://www.linkedin.com/in/antje-worring/
- Zach Kelling (CTO fundador): https://www.linkedin.com/in/zeekay/
