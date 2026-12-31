# SZLHOLDINGS/TinyKhipu-Nano

## Resumen

TinyKhipu-Nano es un artefacto sintetico publicado por SZL Holdings (Stephen P. Lutar Jr.) en Hugging Face. No es un modelo de lenguaje generativo: se trata de un pequeno archivo de pesos en formato NumPy (`tiny_khipu.npz`, 3.568 bytes) que implementa un clasificador de dos clases (NAVIGATE o ABSTAIN) a partir de embeddings de tokens y puntuaciones de "handles" candidatos. El autor lo etiqueta explicitamente como fixture de referencia y prueba sintetica, no como modelo listo para produccion.

El repositorio no incluye `config.json` ni un loader empaquetado para el Hub; la implementacion de la pasada forward vive en el paquete canonico `szl_khipu`, alojado en GitHub. La arquitectura declarada es un pooling de medias sobre embeddings de 12 dimensiones para un vocabulario de 24 tokens, seguido de cabezas de dos clases y de scoring de handles. La clase por defecto es ABSTAIN, no un filtro aplicado a posteriori.

Su relevancia es limitada y acotada: sirve para validar el esquema NAVIGATE/ABSTAIN en pruebas unitarias antes de gastar presupuesto en GPU, y como ejemplo de trazabilidad documental (recibos de entrenamiento, hashes de artefactos, etiquetado de honestidad). Con 0 descargas, 0 likes y un unico commit revisado, no tiene traccion en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pooling de medias sobre embeddings de tokens (24 tokens, 12 dimensiones) con cabezas de dos clases (NAVIGATE/ABSTAIN) y scoring de handles |
| Parametros totales | No disponible como cifra oficial; la matriz E [24x12] + W [2x12] + b [2] + Wc [12] suma 326 valores float64 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitado implicitamente a 24 tokens de vocabulario) |
| Tipos de cuantizacion | No disponible; pesos almacenados en float64 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | NumPy (`.npz`), sin safetensors ni GGUF |
| Libreria declarada | numpy |
| Tamano del repo | 0,0 GB (archivo `tiny_khipu.npz` de 3.568 bytes) |
| Hash SHA-256 reportado | `cc8d0385b2c75079669df809d7e4823f1ad8d9d535aec511446347490b11dff9` (reportado por el recibo, no rehasheado en la revision) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card consiste en un embedding de tokens de forma `[24, 12]` en `float64`, sobre el que se aplica un mean pooling para producir una representacion de 12 dimensiones. Sobre esa representacion actuan dos cabezas: una matriz `W` de forma `[2, 12]` con sesgo `b` de forma `[2]` que produce la decision binaria NAVIGATE/ABSTAIN, y un vector `Wc` de 12 elementos que puntua handles candidatos. No hay atencion, ni mecanismo recurrente, ni capas ocultas adicionales reportadas.

El entrenamiento se describe como sintetico y se documenta en un `TRAINING_RECEIPT.json` con timestamp `2026-08-29T17:11:32.518042+00:00`, semilla `20260721` y 280 pasos. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. El propio autor advierte de que el recibo no vincula la ejecucion de entrenamiento al commit de codigo revisado, que los resultados son sinteticos y que no establecen generalizacion.

## Capacidades

- Clasificacion binaria de una entrada (tokens y handles) en NAVIGATE o ABSTAIN.
- Scoring de handles candidatos mediante el vector `Wc`.
- Trazabilidad documental: la model card incluye recibos de entrenamiento, hashes de artefactos y etiquetado explicito de honestidad (SYNTHETIC, REPORTED, MEASURED, UNAVAILABLE).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio ni capacidades multilingues.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No hay modo thinking.
- No hay plan de entrenamiento con cuantizacion, decodificacion especulativa ni atencion lineal.

## Casos de uso

- Pruebas unitarias del esquema NAVIGATE/ABSTAIN: el fixture permite ejecutar el contrato de decision en CI sin dependencias de GPU ni descarga de pesos grandes, antes de pasar al modelo mayor de 1,5B de la misma familia.
- Validacion de contratos de carga: permite comprobar que un loader de `szl_khipu` interpreta correctamente los arrays `E`, `W`, `b` y `Wc` con `numpy.load(allow_pickle=False)`.
- Ejercicio pedagogico de trazabilidad: el repositorio sirve como plantilla para revisar recibos de entrenamiento, hashes de artefactos y etiquetado de honestidad en procesos de auditoria interna de modelos.
- Test de integracion de rutas de inferencia: la demo asociada documenta una ruta `POST /api/infer` que puede usarse como caso de prueba de extremo a extremo con un artefacto de bajo coste.
- Bateria de regresion de clasificacion por defecto: verifica que la clase ABSTAIN se aplica por defecto y no como filtro posterior en la implementacion canonica.
- Verificacion de reproducibilidad de build: el hash reportado permite comprobar si el archivo reconstruido coincide con el original en una pipeline de integracion continua, aunque el propio autor advierte de que el recibo no esta firmado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas del fixture sintetico, extraidas de un recibo sin firma y etiquetadas como REPORTED y SYNTHETIC:

| Metrica | Valor reportado |
|---|---|
| plan_valid | 1,00 |
| abstain | 1,00 |
| hallucinated | 0 |
| Pasos de entrenamiento | 280 |
| Semilla | 20260721 |

Estos valores no proceden de una evaluacion independiente, no especifican numero de muestras ni particion, y no constituyen una garantia de fiabilidad.

## Requisitos de hardware

- Inferencia en CPU: el archivo `tiny_khipu.npz` ocupa 3.568 bytes y se carga en memoria con `numpy.load`, por lo que funciona en cualquier CPU sin GPU.
- VRAM: 0 GB; no requiere GPU.
- GPU recomendadas: ninguna. Cualquier GPU consumer (o incluso un Raspberry Pi) es mas que suficiente.
- Despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje con peso NN ni GGUF. La carga se realiza via el paquete `szl_khipu` desde el repositorio GitHub.
- Latencia y throughput: no disponibles como medidas firmadas; por la escala del artefacto (326 valores), la inferencia es practicamente instantanea en CPU.
- Consumo energetico: el autor declara UNAVAILABLE salvo que exista un medidor firmado que indique MEASURED.

## Comparativa con modelos similares

No aplica: no hay modelos comparables en la misma categoria porque TinyKhipu-Nano no es un modelo de lenguaje ni un clasificador de proposito general, sino un fixture sintetico de prueba. Como referencia interna de la propia familia, el autor menciona que este fixture es distinto del MLP de cuatro caracteristicas de Atelier y del modelo Khipu 1,5B, sin que se reporten comparativas.

| Modelo | Parametros | Contexto | Licencia | Uso previsto | Disponibilidad |
|---|---|---|---|---|---|
| TinyKhipu-Nano | 326 valores (24x12 + 2x12 + 2 + 12) | No aplica (24 tokens de vocabulario) | Apache-2.0 | Fixture de prueba NAVIGATE/ABSTAIN | Hugging Face, paquete `szl_khipu` |
| Khipu 1,5B | 1,5B (reportado) | No disponible | Apache-2.0 (familia) | No especificado | No accesible al detalle |
| Atelier MLP | No disponible | No disponible | No disponible | No especificado | No especificado |

## Limitaciones y advertencias

- Fixture sintetico, no un modelo de produccion. El propio autor desaconseja cualquier interpretacion de estos datos como modelo util para tareas reales.
- El recibo de entrenamiento no esta firmado y no vincula la ejecucion al commit revisado. Un hash reportado pero no rehasheado no autentica autor ni medicion.
- No incluye `config.json` ni loader para el Hub; la pasada forward solo vive en el paquete canonico `szl_khipu`, lo que impide usar el repo con `transformers` o `vLLM`.
- Vocabulario limitado a 24 tokens; sin contexto extendido, sin capacidad generativa y sin multilingual.
- Las metricas declaradas (`plan_valid=1.0`, `abstain=1.0`, `hallucinated=0`) son sinteticas y no certifican generalizacion ni ausencia de alucinacion en otros datos.
- La capa de honestidad de la model card aclara que GGUF no es objeto firmado y que la unicidad de Λ es conjetura abierta (Conjecture 1 OPEN), no teorema.
- Licencia Apache-2.0, permisible para uso comercial, pero sin garantia de soporte ni mantenimiento.
- La model card cita 749 declaraciones, 14 axiomas, 163 sorries y 8 elementos locked-proven en la Doctrine v11, sin que se aporte evidencia independiente.
- No hay endpoint alojado, revision servida ni garantia de despliegue; la ruta `POST /api/infer` que se menciona es contexto ilustrativo de la aplicacion demo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/TinyKhipu-Nano
- Snapshot revisado de la README: https://huggingface.co/SZLHOLDINGS/TinyKhipu-Nano/blob/d890010f874ecafd3f2f1ef4066d84b810ba775e/README.md
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/TinyKhipu-Nano/blob/d890010f874ecafd3f2f1ef4066d84b810ba775e/TRAINING_RECEIPT.json
- Repositorio canonico: https://github.com/szl-holdings/szl-khipu
- README fuente revisado: https://github.com/szl-holdings/szl-khipu/blob/e53e3d24b22e356eb986c373aee27b3b3e7947ec/hf/TinyKhipu-Nano/README.md
- README fuente (commit alternativo): https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/TinyKhipu-Nano/README.md
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Perfil ORCID del autor: https://orcid.org/0009-0001-0110-4173
