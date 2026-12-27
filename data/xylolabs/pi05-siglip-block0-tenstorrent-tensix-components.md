# Xylolabs/pi05-SigLIP-Block0-Tenstorrent-Tensix-Components

## Resumen

`Xylolabs/pi05-SigLIP-Block0-Tenstorrent-Tensix-Components` es un paquete de componentes de pesos, no un modelo completo. Contiene los pesos del primer bloque vision de SigLIP extraidos de `lerobot/pi05_base` (el modelo de robotica pi0.5 de Physical Intelligence, descrito en arXiv:2504.16054) y preparados para su ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole).

El problema que resuelve es la portabilidad: en lugar de exportar el modelo completo, Xylolabs publica bloques individuales en float32 con un cargador Python (`load_components.py`) que permite a tt-metal ejecutar capas concretas del encoder visual sobre el stack TT-NN. La geometria del bloque corresponde a SigLIP estandar: hidden 1152, 16 cabezas, MLP de 4304, activacion GELU tanh, LayerNorm con eps 1e-6 y QKV fusionado en orden Q-K-V.

Su relevancia es acotada pero practica: cualquier desarrollador que quiera validar o integrar pi0.5 en silicio de Tenstorrent necesita estos pesos en FP32 con ese layout concreto. El repositorio ocupa 0,1 GB en total y la carpeta `siglip-block0-fp32/` pesa 0,06 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque vision SigLIP (transformer) extraido de pi0.5 |
| Parametros totales | No aplica: es un unico bloque del encoder visual (el modelo base pi0.5 tiene 3,35 B, segun la model card) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible (bloque de vision; no procesa texto como secuencia de contexto) |
| Tipos de cuantizacion | FP32 en este repo; la model card documenta benchmarks del modelo base en BF16, `bfloat8_b` (RTN y GPTQ) y `bfloat4_b` (RTN y GPTQ) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Gemma Terms of Use y Prohibited Use Policy; backbone heredado bajo Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El bloque corresponde a la primera capa del encoder visual SigLIP que pi0.5 utiliza para procesar imagenes de entrada junto a observaciones del robot. SigLIP es un transformer de vision con atencion bidireccional, LayerNorm pre-normativa, MLP con GELU tanh y proyecciones QKV fusionadas en una sola matriz en orden Q-K-V. Los hiperparametros documentados son hidden 1152, 16 cabezas de atencion, dimension de MLP 4304 y eps de LayerNorm 1e-6.

No hay entrenamiento adicional por parte de Xylolabs: los pesos se extraen de `lerobot/pi05_base` y se reformatean a FP32 para el grid BFP de TT-NN. La model card incluye una evaluacion en lazo cerrado sobre `lerobot/pi05_libero_finetuned_v044` (commit `7152f13e34c6`, 3,35 B parametros, 452 lineas transformer cuantizadas) en tres suites LIBERO (Spatial, Goal y LIBERO-10), con 50 episodios emparejados en MuJoCo por suite y 150 por brazo. Los datos que se muestran corresponden al modelo base cuantizado, no al bloque aislado.

## Capacidades

- Extraccion de caracteristicas visuales para el primer bloque del encoder SigLIP de pi0.5.
- Carga directa en NPUs Tenstorrent Tensix mediante el cargador `load_components.py` incluido en la carpeta `siglip-block0-fp32/`.
- Generacion de embeddings de imagen compatibles con la geometria upstream de SigLIP (hidden 1152, 16 cabezas, MLP 4304).
- Integracion en pipelines de robotica: la model card documenta el uso junto al modelo pi0.5 completo (VLM y expert) en evaluaciones LIBERO sobre TT-NN.
- Soporte multilingue: no; el modelo base esta etiquetado como ingles.
- Tool calling, agentes, razonamiento multi-paso o modo thinking: no aplica a este artefacto (es un bloque de pesos, no un modelo conversacional).

## Casos de uso

- Validacion de portabilidad a Tenstorrent: cargar el bloque con `load_components.py`, comprobar shapes y dtypes (esperado FP32) y verificar que la geometria coincide con la de SigLIP antes de compilar grafas en tt-metal.
- Prototipado de encoders visuales en Wormhole o Blackhole: usar el bloque como unidad de prueba para medir latencia y throughput en el grid BFP de TT-NN sin mover el modelo completo de 3,35 B.
- Reproduccion de la evaluacion LIBERO: el bloque forma parte del pipeline que la model card usa para medir exito en tareas de manipulacion (94,0 % en Spatial con BF16, por ejemplo) sobre 50 episodios por suite en MuJoCo.
- Benchmark de cuantizacion: comparar precisiones de la tabla publicada (`bfloat8_b` RTN, `bfloat4_b` GPTQ, etc.) y validar que la cuantizacion de un bloque concreto no degrada la tarea downstream.
- Integracion en un stack de robotica de investigacion: sustituir o verificar el bloque original en un fork de `lerobot` antes de exportar pesos completos a un acelerador.
- Auditoria de pesos: inspeccionar los tensores individuales (nombres, shapes, dtypes) de una capa de SigLIP para confirmar orden Q-K-V y eps del LayerNorm antes de fusionar y exportar.

## Benchmarks y rendimiento

La model card publica resultados en lazo cerrado sobre LIBERO para el modelo `pi05_libero_finetuned_v044` cuantizado (no para el bloque aislado):

| Precision | Spatial (50) | Goal (50) | LIBERO-10 (50) | Combined (150) | OL Cos | OL nRMSE | EEF drift |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BF16 | 94.0% | 96.0% | 96.0% | 143/150 (95.3%) | 1.0000 | 0.000 | 0.00 cm |
| `bfloat8_b` (RTN) | 96.0% | 94.0% | 94.0% | 142/150 (94.7%) | 0.9996 | 0.027 | 1.21 cm |
| `bfloat4_b` (GPTQ) | 94.0% | 92.0% | 92.0% | 139/150 (92.7%) | 0.9975 | 0.071 | 1.68 cm |
| VLM `bfloat8_b` + Expert `bfloat4_b` | 96.0% | 96.0% | 86.0% | 139/150 (92.7%) | 0.9979 | 0.067 | 2.91 cm |
| `bfloat4_b` (RTN) | 94.0% | 84.0% | 84.0% | 131/150 (87.3%) | 0.9956 | 0.095 | 3.15 cm |

No se han publicado resultados de benchmarks en la informacion disponible para el bloque de SigLIP de forma aislada.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 0,06 GB en FP32 dentro de un repo de 0,1 GB; cabe en cualquier GPU consumer y en memoria de un SoC.
- GPU y aceleradores recomendados: NPUs Tenstorrent Wormhole y Blackhole (el destino para el que se preparan los pesos). En GPU convencional el bloque puede ejecutarse con PyTorch, aunque no es el objetivo del repositorio.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: carga mediante `load_components.py` del propio repo y ejecucion en tt-metal (TT-NN); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponible. Solo hay metricas cualitativas de error de evaluacion (OL Cos, OL nRMSE, EEF drift) del modelo completo en TT-NN.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Parametros | Contexto | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Xylolabs pi05-SigLIP-Block0-Tensix | Bloque de pesos (1 capa SigLIP) | No aplica (3,35 B el base) | No disponible | Gemma + Apache 2.0 heredado | Hugging Face, 40 descargas |
| lerobot/pi05_base | Modelo completo VLA/VLM | 3,35 B | No disponible | Gemma (segun model card) | Hugging Face |
| lerobot/pi05_libero_finetuned_v044 | Modelo completo ajustado | 3,35 B | No disponible | Gemma | Hugging Face |
| google/paligemma-3b-pt-224 | VLM completo (backbone visual SigLIP) | ~3 B | No disponible | Gemma | Hugging Face |

La comparativa se limita a modelos de la misma familia o relacionados con SigLIP/pi0.5; no se identifican otros paquetes de bloques Tenstorrent para SigLIP en la informacion disponible.

## Limitaciones y advertencias

- Es un bloque de pesos, no un modelo ejecutable: no genera texto, no toma decisiones robotica y no puede usarse de forma autonoma.
- Los resultados LIBERO publicados corresponden a `pi05_libero_finetuned_v044` cuantizado en TT-NN, no al bloque aislado; no deben citarse como rendimiento de este repositorio.
- La licencia Gemma impone restricciones adicionales a las de Apache 2.0: la model card remite a `GEMMA_TERMS.txt`, `GEMMA_PROHIBITED_USE_POLICY.txt`, `LICENSE` y `NOTICE`. El backbone heredado mantiene Apache 2.0 en `APACHE_LICENSE` y el cargador en `CODE_LICENSE`; hay que verificar terminos antes de uso comercial.
- La geometria esta fijada a SigLIP upstream (hidden 1152, 16 cabezas, MLP 4304, GELU tanh, LayerNorm eps 1e-6, QKV fusionado en orden Q-K-V). Cualquier modelo de entrada que no cumpla estos valores no cargara.
- El idioma declarado es ingles y no se documentan capacidades multilingues.
- La cuantizacion del modelo base en `bfloat4_b` RTN reduce la tasa combinada a 131/150 (87,3 %) y aumenta el drift EEF a 3,15 cm frente a 0,00 cm en BF16; a tener en cuenta en tareas de precision milimetrica.
- No se documentan sesgos ni tasas de alucinacion especificas; en unablica de robotica conviene validar en simulacion (LIBERO/MuJoCo) antes de llevar el pipeline a hardware real.
- Proyecto comunitario independiente: la model card declara no estar afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/pi05-SigLIP-Block0-Tenstorrent-Tensix-Components
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Modelo ajustado LIBERO: https://huggingface.co/lerobot/pi05_libero_finetuned_v044
- Paper (arXiv:2504.16054): https://huggingface.co/papers/2504.16054
- Backbone visual: https://huggingface.co/google/paligemma-3b-pt-224
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tenstorrent tt-metal: https://github.com/tenstorrent/tt-metal
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/pi05-base-tenstorrent-tensix/
- Repositorio relacionado: https://huggingface.co/Xylolabs/pi05-base-Tenstorrent-Tensix
