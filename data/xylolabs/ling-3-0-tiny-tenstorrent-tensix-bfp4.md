# Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4

## Resumen

Ling-3.0-tiny-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo original emplea una arquitectura hibrida bailing_hybrid, y esta variante aplica cuantizacion en bloque de punto flotante (block-floating-point, formato bfloat4_b) a los modulos KDA y MLA, al MLP denso, a los expertos y a la cabeza LM, manteniendo el resto de los pesos en bf16 o float32.

El paquete cuantizado ocupa 4,794 GB empaquetado frente a los 15,8 GB del repositorio completo, lo que reduce el peso en aproximadamente un 70 % y facilita el despliegue en hardware NPU con memoria limitada. La ficha tecnica del autor reporta una KL media de 0,0903 respecto al modelo BF16 sobre 16.276 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana), dentro del limite de 1,5 veces la referencia Q4_K_M.

Su relevancia actual radica en que permite ejecutar un modelo de generacion de texto con arquitectura hibrida y modulos de atencion lineal en silicio Tenstorrent, un ecosistema emergente alternativo a GPU, con scripts de empaquetado y verificacion incluidos y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (transformer hibrido con modulos KDA y MLA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block-floating-point bfloat4_b (KDA, MLA, MLP denso, expertos y LM head); resto en bf16/float32 |
| Idiomas soportados | no disponible (la evaluacion de KL cubre ingles y coreano) |
| Licencia | MIT (codigo original bajo Apache-2.0) |
| Formato de pesos | safetensors, empaquetado para Tenstorrent Tensix (tt-metal/ttnn/tt-forge) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.0-tiny sigue una arquitectura hibrida denominada bailing_hybrid, que combina mecanismos de atencion lineal tipo KDA (kernelized linear attention) con MLA (multi-head latent attention). Esta variante de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento en bloque de punto flotante con formato bfloat4_b sobre los modulos KDA, MLA, el MLP denso, los expertos y la cabeza de lenguaje, dejando el resto de tensores en bf16 o float32 para preservar precision.

El proceso de empaquetado para Tensix introduce una reorganizacion especifica de pesos en las capas 3, 7, 11, 15, 19 y 23: en q_b_proj se conservan las primeras 128 filas por cabeza y se reordenan las ultimas 64 en filas pares seguidas de impares; en kv_a_proj_with_mqa se conservan las primeras 512 filas y se aplica la misma permutacion par/impar a las ultimas 64. Esta disposicion debe respetarse al implementar los pares rotatorios. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con arquitectura hibrida de atencion lineal y atencion latente.
- Ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal, ttnn y tt-forge.
- Compatibilidad con el codigo de modelado original de inclusionAI (requiere trust_remote_code=True, Transformers 4.57.1 y flash-linear-attention 0.4.2).
- Cuantizacion en bloque de punto flotante con formato bfloat4_b para reducir huella de memoria.
- Scripts de empaquetado (pack_tensix.py) y verificacion (verify_grid.py) incluidos en el repositorio.
- Capacidades multilingues: la evaluacion de KL cubre ingles y coreano; no se detalla la lista completa de idiomas.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia de generacion de texto en hardware Tenstorrent: el modelo esta empaquetado especificamente para NPU Tensix (Wormhole, Blackhole), por lo que se emplearia en despliegues sobre placas Tenstorrent donde no hay GPU disponible.
- Evaluacion de cuantizacion bfloat4_b en produccion: util para medir la degradacion real (KL media de 0,0903 frente a BF16) al sustituir pesos bf16 por bfloat4_b en modulos criticos como MLA y KDA.
- Prototipado de arquitecturas hibridas de atencion lineal: sirve como referencia para desarrolladores que quieran probar modelos con KDA y MLA en entornos de investigacion con licencia MIT.
- Despliegue en memoria reducida: el paquete de 4,794 GB permite ejecutar el modelo en dispositivos con menos de 8 GB de memoria dedicada, algo inviable con los 15,8 GB del repositorio completo.
- Integracion en pipelines de Transformers: al conservar el codigo de modelado original, puede cargarse con trust_remote_code=True en flujos existentes de Hugging Face para pruebas de generacion.
- Benchmarking de silicio alternativo: comparar el rendimiento de Ling-3.0-tiny en Tensix frente a ejecuciones en GPU para decidir la plataforma de inferencia.
- Validacion de empaquetado: los scripts pack_tensix.py y verify_grid.py permiten reproducir y verificar la disposicion de pesos antes de desplegar en produccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4/) | 4,794 GB |
| KL media frente a BF16 | 0,0903 |
| Posiciones evaluadas | 16.276 (WikiText-2 test, Wikipedia coreana) |
| Limite de referencia | 1,5 veces la KL de Q4_K_M |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el paquete bfp4 ocupa 4,794 GB empaquetado; el repositorio completo, 15,8 GB. La memoria de ejecucion real no esta documentada.
- GPU recomendadas: no aplica; el modelo esta orientado a NPU Tenstorrent Tensix (Wormhole y Blackhole).
- Compatibilidad con GPU consumer: no disponible; el empaquetado esta disenado para Tensix, aunque el codigo original requiere dependencias CUDA/FLA para el quickstart.
- Opciones de despliegue: tt-metal, ttnn y tt-forge sobre Tenstorrent; scripts pack_tensix.py y verify_grid.py para preparar y verificar los pesos.
- Dependencias: Transformers 4.57.1 y flash-linear-attention 0.4.2 con trust_remote_code=True.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | bfloat4_b (block-floating-point) | MIT | Tenstorrent Tensix |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | bf16 (original) | MIT | GPU/CPU |
| Referencia Q4_K_M | no disponible | no disponible | Q4_K_M | no disponible | GPU/CPU |

La comparativa se limita al modelo base y a la referencia de cuantizacion Q4_K_M citada por el autor; no se dispone de datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion bfloat4_b introduce una degradacion medible: KL media de 0,0903 frente a BF16, aunque dentro del limite declarado.
- El modelo esta empaquetado para Tenstorrent Tensix; no es directamente ejecutable en GPU sin adaptar el formato de pesos.
- Requiere reordenar pesos en capas concretas (3, 7, 11, 15, 19, 23) y respetar la permutacion par/impar en los pares rotatorios; una implementacion incorrecta produce resultados erroneos.
- El quickstart necesita dependencias CUDA/FLA del codigo original, lo que complica su uso en entornos sin GPU.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma mas alla de la evaluacion en ingles y coreano.
- Licencia MIT para los pesos; el archivo de modelado original conserva cabecera Apache-2.0 y los scripts de Xylolabs tienen su propia licencia en LICENSE-CODE.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de scripts: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: incluido en el repositorio de Hugging Face del modelo
