# scragnog/ACE-Music-V1-Flash-GGUF

## Resumen

ACE Music v1 Flash es un sistema de generacion de musica a partir de texto desarrollado por TimeDomain, Inc. (bajo la marca ACE Music). No se trata de un unico modelo, sino de una cadena de tres componentes: un modelo de lenguaje encargado de la planificacion, el score ABC y la emision de tokens musicales; un transformer de difusion (DiT) con flow matching que genera los latentes acusticos; y un decodificador de audio que convierte esos latentes en audio estereo a 48 kHz. El repositorio aqui descrito es una conversion a GGUF de los pesos originales, publicada por el usuario scragnog para su motor de inferencia HOT-Step CPP.

El modelo de lenguaje es un Qwen3.5-2B con arquitectura "looped" (reutilizacion de capas), con 181.078.274 parametros reportados en los safetensors del repo. La publicacion incluye los tres componentes en precision completa (bf16/f16) y dos niveles de cuantizacion (Q8_0 y Q4_K_M) para el LM y el DiT. El repo ocupa 21,7 GB en total, aunque cada archivo individual es mucho mas pequeno y se descarga por separado.

La relevancia de esta ficha es doble: por un lado documenta un pipeline de generacion musical completa en formato GGUF, apto para ejecucion local; por otro, advierte de que los archivos son modificaciones (conversiones y cuantizaciones) y no la release original, y de que la licencia comunitaria impone condiciones concretas de uso comercial. No hay informacion publica sobre benchmarks, idiomas soportados ni datos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres componentes: LM "looped" basado en Qwen3.5-2B (planificacion, score ABC y tokens musicales), DiT con flow matching y decodificador de audio a 48 kHz estereo |
| Parametros totales | 181.078.274 (segun safetensors del repo; corresponde al componente LM) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16/f16 (precision completa), Q8_0, Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | ACE Music v1 Flash Community License Agreement (TimeDomain, Inc., 2026); uso comercial permitido por debajo de 500.000 USD de ingresos anuales |
| Formato de pesos | GGUF (conversiones de los pesos originales; no son safetensors ni la release oficial) |

## Arquitectura y entrenamiento

El sistema combina tres etapas. La primera es un modelo de lenguaje con arquitectura "looped" derivada de Qwen3.5-2B, que se encarga de la planificacion de la pieza, la generacion del score en notacion ABC y la emision de tokens musicales. La segunda es un transformer de difusion (DiT) entrenado con flow matching, que transforma esas condiciones en latentes acusticos. La tercera es un decodificador de audio que convierte los latentes en audio estereo a 48 kHz. Los pesos completos ocupan aproximadamente 4,1 GB (LM), 5,9 GB (DiT) y 0,4 GB (decoder), lo que confirma que el LM de 181 M de parametros no es el unico componente relevante en tamano.

Las cuantizaciones Q8_0 y Q4_K_M se generaron con una importance matrix calculada a partir de 16 canciones de calibracion. Solo se cuantizan las multiplicaciones matriciales grandes de cada capa: el LM mantiene en precision completa el embedding y la head, el estado de bucle y las entradas de decaimiento de delta-net; el DiT conserva las tablas de texto y las proyecciones de entrada, salida y timestep. Todos los archivos requieren el decodificador F16. No hay informacion disponible sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de musica a partir de descripciones textuales (text-to-music), con salida en audio estereo a 48 kHz.
- Planificacion estructurada de la pieza mediante el LM, que produce un score en notacion ABC antes de la sintesis.
- Generacion de tokens musicales intermedios que condicionan el DiT de flow matching.
- Ejecucion local mediante el motor HOT-Step CPP, que descarga los GGUF desde su Model Manager.
- Cuantizacion selectiva que permite reducir el peso del LM a 2,2 GB (Q4_K_M) y el del DiT a 2,6 GB (Q4_K_M) manteniendo ciertas capas en precision completa.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Produccion musical asistida en local: un compositor puede generar bocetos completos a partir de una descripcion textual usando los GGUF Q4_K_M en una estacion de trabajo con GPU de consumo, y luego editar el resultado en su DAW.
- Prototipado rapido de bandas sonoras: el LM planifica la estructura y el DiT sintetiza el audio, lo que permite iterar sobre variaciones de genero, tempo o instrumentacion sin depender de servicios en la nube.
- Integracion en herramientas de creacion musical: el formato GGUF y el motor HOT-Step CPP facilitan empaquetar el pipeline dentro de aplicaciones de escritorio que gestionan la descarga de modelos por componente.
- Investigacion sobre generacion musical: al estar disponibles los pesos en bf16 y las versiones cuantizadas, se pueden comparar efectos de cuantizacion sobre la calidad musical usando la guia del motor como referencia.
- Generacion de musica para contenido audiovisual de bajo presupuesto: la licencia permite uso comercial por debajo de 500.000 USD de ingresos anuales, con la obligacion de atribuir "ACE Music" enlazando a acemusic.ai.
- Despliegue en entornos sin conectividad: al ejecutarse con pesos locales en GGUF, el pipeline puede operar en maquinas aisladas una vez descargados los archivos, util para estudios o laboratorios con requisitos de privacidad.
- Experimentacion con cuantizacion selectiva: la importance matrix de 16 canciones y la conservacion de capas criticas en precision completa sirven como caso de estudio para ajustar tecnicas de cuantizacion en modelos generativos de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la guia del motor de HOT-Step (`docs/dev/engine.md`) para consultar la calidad medida frente a precision completa, pero no se incluyen cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada: el pipeline completo en Q4_K_M suma aproximadamente 2,2 GB (LM) + 2,6 GB (DiT) + 0,4 GB (decoder) = 5,2 GB de pesos, mas overhead de activaciones y buffers de inferencia no especificado.
- En Q8_0, los pesos suman aproximadamente 2,8 GB + 3,7 GB + 0,4 GB = 6,9 GB.
- En precision completa, los pesos suman aproximadamente 4,1 GB + 5,9 GB + 0,4 GB = 10,4 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de los pesos, las configuraciones Q4_K_M y Q8_0 son compatibles con GPUs de consumo con 8-12 GB de VRAM; la version completa requiere al menos 12-16 GB.
- Opciones de despliegue: motor HOT-Step CPP (unico soportado segun la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de text-to-music con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Los archivos del repo son modificaciones (conversiones y cuantizaciones) y no la release oficial de ACE Music v1 Flash; pueden diferir de los pesos originales.
- Todos los archivos requieren el decodificador F16; no es posible usar el LM o el DiT de forma aislada.
- La licencia comunitaria limita el uso comercial a empresas con ingresos anuales inferiores a 500.000 USD y exige mostrar "ACE Music" enlazado a https://acemusic.ai en los productos que lo usen.
- El modelo esta licenciado por TimeDomain, Inc. bajo un acuerdo propio; no es una licencia open source estandar y conviene revisar el texto completo en `LICENSE` antes de produccion.
- No hay informacion sobre sesgos, riesgo de alucinacion musical, limitaciones de contexto ni cobertura de idiomas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria conocida.
- Solo se documenta soporte para el motor HOT-Step CPP; la integracion con otros runtimes GGUF no esta verificada.
- El rendimiento de las cuantizaciones Q8_0 y Q4_K_M frente a precision completa no se cuantifica en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scragnog/ACE-Music-V1-Flash-GGUF
- Sitio oficial de ACE Music: https://acemusic.ai
- Motor HOT-Step CPP: https://github.com/scragnog/HOT-Step-CPP
