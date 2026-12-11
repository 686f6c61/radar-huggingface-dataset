# SZLHOLDINGS/szl-khipu

## Resumen

SZL Khipu (identificador `SZLHOLDINGS/szl-khipu`) es un paquete de software en Python y NumPy publicado en Hugging Face por SZL Holdings, no un modelo de lenguaje entrenado. Su funcion es enlazar ejecuciones ("knot the run"), encadenar recibos criptograficos con sha256 y fallar de forma cerrada cuando una cadena se rompe o un eje de evaluacion queda a cero. Incluye un gate advisory denominado Lambda, una atencion experimental llamada YARQA y un esbozo de red minima (TinyKhipu-Nano) con salidas NAVIGATE/ABSTAIN.

El artefacto se presenta explicitamente como "Software / reference" y su model card aclara de forma reiterada que no es un checkpoint entrenado, que no es un fine-tune de Qwen, que no es un rehost de FlashAttention y que no publica ningun modelo de 1.5B. La biblioteca declarada es `numpy`, el tamano del repositorio es de 0.0 GB y no hay pesos en formato safetensors ni GGUF. Por tanto, cualquier evaluacion como modelo generativo debe descartarse: aqui no hay parametros entrenados, ni tokenizador, ni ventana de contexto.

La relevancia actual es acotada y de nicho: propone un patron de "IA gobernada" basado en recibos verificables y validacion fail-closed, util para quien investigue trazabilidad de ejecuciones, pero sin capacidades de inferencia de lenguaje. Las descargas y likes son cero, y el proyecto se encuentra en fase de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete Python/NumPy con kernels de referencia; incluye atencion experimental YARQA y una red minima TinyKhipu-Nano (no es un transformer entrenado) |
| Parametros totales | no disponible (la red TinyKhipu-Nano se describe como "unos pocos miles de floats"; no hay recuento oficial) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no hay pesos; el artefacto es codigo fuente Python (`szl_khipu/`) y metadatos |

## Arquitectura y entrenamiento

El paquete implementa un kernel de cinco organos ("five-organ fail-closed kernel") vinculado al repositorio `szl-holdings/anatomy`, con componentes denominados HEART/YUYAY, YAWAR, YACHAY, OTel y el esqueleto Khipu. La atencion YARQA se describe como "contiguous canals": se atiende solo dentro del compartimento y la fuga se trata como cota. El gate Lambda es una media geometrica ponderada sobre 13 ejes Yuyay, marcada como advisory y con `proven_trust` siempre en falso.

No hay entrenamiento de un modelo de lenguaje. La seccion "Flagship55 Khipu research design" es un diseno de investigacion con tres roles de especialista (YACHAY como profesor, WILLAY como guia y KHIPU como esceptico) que, segun la propia model card, no estan entrenados, cargados ni desplegados. El manifiesto contiene 13 ejemplos de dataset solo para revision y un indice separado con 91 referencias publicas fijadas por origen. Los recibos registran sha256 de pesos, semilla, pasos y perdida, con honestidad REPORTED y julios en null.

## Capacidades

- Generacion de texto: no disponible; el artefacto no incluye un modelo de lenguaje.
- Razonamiento, codigo y matematicas: no disponible como capacidades del modelo.
- Vision y audio: no disponibles.
- Tool calling / function calling: no disponible como capacidad generativa; el paquete expone utilidades Python invocables.
- Agentes y razonamiento multi-paso: no disponible; ReceiptAgent-Nano define un clasificador de cuatro clases (0=ALLOW, 1=WARN, 2=BLOCKED, 3=ESCALATE) cuya decision autoritativa sigue siendo la comprobacion determinista `rule_check`.
- Capacidades multilingues: no disponibles.
- Capacidad especial: encadenamiento de recibos con sha256 de pesos, semilla, pasos y perdida, y validacion fail-closed de integridad; TinyKhipu-Nano produce NAVIGATE/ABSTAIN con filtro duro de identificadores.

## Casos de uso

- Auditoria de ejecuciones de entrenamiento: el paquete permite enlazar cada ejecucion y emitir un recibo con sha256 de pesos, semilla, pasos y perdida, de modo que un tercero pueda verificar la cadena sin confiar en el autor.
- Validacion de integridad en pipelines de publicacion: el flujo `publish-hf` solo confirma una publicacion cuando la lectura inmutable del proveedor coincide byte a byte con los blobs de Git, lo que sirve como control de calidad en despliegues de artefactos.
- Investigacion sobre IA gobernada: el gate Lambda y los 13 ejes Yuyay ofrecen un marco reproducible para estudiar politicas advisory con `proven_trust` desactivado por defecto.
- Prototipado de clasificadores de politica: ReceiptAgent-Nano define las clases ALLOW, WARN, BLOCKED y ESCALATE, util como esqueleto para sistemas de decision que exigen que la regla determinista prevalezca sobre la prediccion aprendida.
- Experimentacion con atencion restringida: la atencion YARQA por canales contiguos permite reproducir en NumPy el comportamiento de atencion compartimentada y medir la cota de fuga en entornos controlados.
- Docencia y referencia: al no requerir GPU ni pesos, el paquete se puede ejecutar en CPU para ilustrar fail-closed, encadenamiento de recibos y validacion de manifiestos en cursos de ingenieria de IA.
- Verificacion de procedencia de artefactos: `MODEL_SOURCE_BINDING.json` registra el commit, el arbol y el digest de cada fichero, lo que facilita la trazabilidad en cadenas de suministro de software.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que CUDA y la medicion de energia estan UNAVAILABLE y que el paquete y los fixtures Nano no cualifican ningun checkpoint de 1.5B.

## Requisitos de hardware

- VRAM: no aplica; no hay pesos de modelo que cargar. La ejecucion es en CPU con NumPy.
- GPU recomendadas: no disponibles; CUDA figura como UNAVAILABLE en la documentacion del proyecto.
- GPU de consumo: no aplica, al no existir inferencia de red neuronal entrenada.
- Despliegue: no procede vLLM, llama.cpp, Ollama ni TGI; el artefacto se distribuye como paquete Python (`szl_khipu/`) instalable desde el repositorio.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo generativo y no existe una categoria comparable de modelos de lenguaje con la que contrastarlo en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo entrenado: la propia model card indica que el diseno Flagship55 "NOT A TRAINED MODEL" y que los roles de especialista no estan entrenados ni desplegados.
- El gate Lambda es advisory: la Conjetura 1 figura como OPEN y `proven_trust` es siempre falso, por lo que no debe interpretarse como garantia de confianza.
- CUDA y la medicion de energia estan marcados como UNAVAILABLE; el enlace de codigo fuente no constituye un despliegue en produccion.
- Los fixtures Nano no cualifican un checkpoint de 1.5B; las tarjetas de SZL-Khipu-1.5B, KHIPU-R2 y ReceiptAgent 1.5B permanecen como RESEARCH y no se producen en este repositorio.
- No es un fine-tune ni un rehost de Qwen, ni un rehost de FlashAttention; cualquier afirmacion en ese sentido seria incorrecta.
- El indice de 91 datasets y el paquete de triada no conceden derechos sobre los datos, autoridad de entrenamiento, evaluacion independiente, publicacion ni cualificacion para produccion.
- Licencia Apache 2.0 para el software; el arte visual Orbit se distribuye bajo CC BY 4.0 con aviso de marca separado.
- Riesgo de alucinacion: no aplica como modelo generativo, pero el uso del paquete no valida por si mismo la veracidad de los datos que se enlacen en los recibos.
- Idiomas soportados: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-khipu
- Kernels en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-khipu-kernels
- Demo en Spaces (Command Lab): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Repositorio canonico en GitHub: https://github.com/szl-holdings/szl-khipu
- README de evidencia: https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/README.md
- Diseno de investigacion Flagship55: https://github.com/szl-holdings/szl-khipu/blob/main/docs/FLAGSHIP55_KHIPU_FABRIC.md
- Manifiesto Flagship55: https://github.com/szl-holdings/szl-khipu/blob/main/research/flagship55/manifest.v0.json
- Validador fail-closed: https://github.com/szl-holdings/szl-khipu/blob/main/research/flagship55/validate_manifest.py
- Paquete de triada offline: https://github.com/szl-holdings/szl-khipu/blob/main/research/flagship55/triad_packet.py
- Indice de 91 datasets publicos: https://github.com/szl-holdings/szl-khipu/blob/main/research/flagship55/public_dataset_index.v1.json
- Organizacion en GitHub: https://github.com/szl-holdings
- Repositorio anatomy: https://github.com/szl-holdings/anatomy
- Repositorio de marca y arte: https://github.com/szl-holdings/szl-brand
- Producto: https://a-11-oy.com
- Pruebas: https://a11oy.net
- Paper referenciado en tags: arxiv:2412.05496
