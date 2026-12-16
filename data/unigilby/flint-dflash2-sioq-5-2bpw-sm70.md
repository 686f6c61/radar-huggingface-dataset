# unigilby/Flint-DFlash2-SiOQ-5.2bpw-sm70

## Resumen

Flint-DFlash2-SiOQ-5.2bpw-sm70 es una distribucion cuantizada del modelo base `incoai/Flint-DFlash2`, publicada por el usuario `unigilby` bajo la etiqueta `sioq`. Se trata de un empaquetado en el formato SiOQ (TensorFold) a 5,2 bits por peso (bpw) y compilado para el objetivo de arquitectura GPU `sm_70` (Volta). El repositorio ocupa 0,3 GB, lo que sugiere un modelo de pequeno tamano o un subconjunto de pesos cuantizados del modelo original.

El modelo ha sido marcado como "moved" (movido): segun la model card, todos los lanzamientos SiOQ se han consolidado en repositorios universales por modelo dentro de la organizacion `OpenSiOQ`, en concreto `OpenSiOQ/Flint-1.1` (subcarpeta `DFlash2-5.2bpw/`). El nuevo empaquetado usa contenedores canonicos alineados a 16 KiB (`SIOQ_ABI_CANONICAL = 16`) que ejecutan sin copia tanto en Blackwell `sm_12x` como en Volta `sm_70`, eliminando la duplicacion por ABI de hardware.

Su relevancia es limitada y de nicho: se trata de una build experimental de cuantizacion para un runtime concreto (TensorFold, rama `sioq`), con muy pocas descargas (39) y sin metricas publicadas. Es util unicamente como referencia de compatibilidad del formato SiOQ, no como un modelo recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `incoai/Flint-DFlash2`; arquitectura no especificada en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | SiOQ a 5,2 bpw (bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | SiOQ (contenedor TensorFold; libreria `tensorfold`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `incoai/Flint-DFlash2` ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La unica informacion tecnica disponible corresponde al empaquetado de cuantizacion: formato SiOQ v0.9.3 en contenedores canonicos alineados a 16 KiB (`SIOQ_ABI_CANONICAL = 16`), disenados para ejecucion zero-copy en GPUs Blackwell `sm_12x` y Volta `sm_70`, con cuantizacion de 5,2 bpw.

El runtime asociado es `gilby/TensorFold` (rama `sioq`), que actua como motor de ejecucion para los contenedores SiOQ. No hay informacion sobre innovaciones de arquitectura del modelo (atencion lineal, decodificacion especulativa, MoE, SSM, etc.).

## Capacidades

- Generacion de texto (pipeline declarado: `text-generation`).
- No hay informacion sobre razonamiento, codigo, matematicas, vision o audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Evaluacion de compatibilidad del formato SiOQ: usar este repositorio para verificar que el runtime TensorFold (rama `sioq`) carga correctamente contenedores cuantizados a 5,2 bpw en GPUs Volta `sm_70`. Es adecuado porque el paquete esta compilado especificamente para ese objetivo.
- Pruebas de cuantizacion a 5,2 bpw: comparar la calidad de generacion frente al modelo base sin cuantizar `incoai/Flint-DFlash2` para medir la degradacion introducida por la cuantizacion SiOQ. Requiere disponer del modelo base y del runtime.
- Integracion en pipelines de investigacion sobre formatos de pesos: servir como ejemplo de contenedor canonico alineado a 16 KiB y de empaquetado universal sin duplicacion por ABI de hardware.
- Benchmarking de memoria y throughput en Volta: medir el footprint en VRAM y la latencia de inferencia de un contenedor SiOQ de 0,3 GB en tarjetas V100, como referencia para dimensionar despliegues.
- Reproduccion de builds comunitarias: validar el comando de descarga del repositorio consolidado `OpenSiOQ/Flint-1.1` (subcarpeta `DFlash2-5.2bpw/`) frente a este repositorio antiguo.
- Uso educativo sobre cuantizacion post-entrenamiento: ilustrar el flujo de conversion de un modelo de texto a un formato de cuantizacion especifico de runtime con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,3 GB, por lo que el peso en disco y en VRAM de los pesos cuantizados es de aproximadamente 0,3 GB; el overhead adicional del runtime y de los buffers de activacion no esta disponible.
- GPU recomendadas: el empaquetado esta compilado para `sm_70` (Volta, por ejemplo V100) y, segun la model card, el contenedor universal consolidado ejecuta tambien en Blackwell `sm_12x`.
- GPU de consumo: no hay informacion que confirme compatibilidad con GPUs consumer; el objetivo declarado es `sm_70`, no arquitecturas consumer como Ampere o Ada.
- Opciones de despliegue: runtime `gilby/TensorFold` (rama `sioq`), libreria `tensorfold`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-DFlash2-SiOQ-5.2bpw-sm70 (este) | no disponible | no disponible | SiOQ 5,2 bpw | apache-2.0 | Hugging Face (39 descargas) |
| incoai/Flint-DFlash2 | no disponible | no disponible | pesos originales | no disponible | Hugging Face (modelo base) |
| OpenSiOQ/Flint-1.1 (DFlash2-5.2bpw) | no disponible | no disponible | SiOQ 5,2 bpw, contenedor canonico 16 KiB | no disponible | Hugging Face (repositorio consolidado) |

No se dispone de datos de parametros, contexto ni rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Repositorio marcado como "moved": el mantenimiento se traslada a `OpenSiOQ/Flint-1.1`; este repositorio puede quedar obsoleto o sin actualizaciones.
- Sin metricas de calidad ni benchmarks publicados: no es posible evaluar la degradacion por cuantizacion a 5,2 bpw.
- Sin informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del modelo base.
- Compatibilidad de hardware restringida: el paquete esta compilado para `sm_70`; el contenedor universal consolidado anade `sm_12x`, pero no se documentan otras arquitecturas.
- Dependencia de un runtime especifico (`TensorFold`, rama `sioq`) y de la libreria `tensorfold`, lo que limita la portabilidad frente a formatos estandar como GGUF o safetensors.
- Licencia Apache 2.0 declarada en el repositorio, pero la licencia del modelo base `incoai/Flint-DFlash2` no esta confirmada en la informacion disponible; conviene verificarla antes de uso comercial.
- Numero muy bajo de descargas (39) y cero likes: senal de adopcion minima y poca validacion comunitaria.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/unigilby/Flint-DFlash2-SiOQ-5.2bpw-sm70
- Repositorio consolidado: https://huggingface.co/OpenSiOQ/Flint-1.1
- Organizacion OpenSiOQ: https://huggingface.co/OpenSiOQ
- Modelo base: https://huggingface.co/incoai/Flint-DFlash2
- Runtime TensorFold (rama `sioq`): https://github.com/gilby/TensorFold/tree/sioq
