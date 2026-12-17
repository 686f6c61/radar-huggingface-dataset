# Xylolabs/Ling-3.0-tiny-Tensix-BFP4

## Resumen

Ling-3.0-tiny-Tensix-BFP4 es una version cuantizada del modelo inclusionAI/Ling-3.0-tiny, preparada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base emplea una arquitectura hibrida denominada "bailing_hybrid" y esta orientado a generacion de texto; esta variante cuantiza los pesos a formato block-floating-point bfloat4_b (BFP4) para reducir el peso en disco y adaptarse al hardware Tensix.

La relevancia de esta ficha radica en que no es un modelo generalista al uso, sino un artefacto de despliegue especifico para NPUs de Tenstorrent: requiere el codigo de modelado original con `trust_remote_code=True`, Transformers 4.57.1 y flash-linear-attention 0.4.2, ademas de scripts de empaquetado y verificacion propios. El repositorio ocupa 15,8 GB, mientras que la carpeta `bfp4/` empaquetada ocupa 4,794 GB, con una divergencia media de KL de 0,0903 frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (hibrida, con modulos KDA y MLA segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en KDA, MLA, MLP densa, expertos y LM head; resto en bf16/float32) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 15,8 GB; carpeta `bfp4/` empaquetada de 4,794 GB) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.0-tiny, con arquitectura hibrida etiquetada como `bailing_hybrid`. La model card de esta variante menciona explicitamente modulos KDA (kernelized linear attention) y MLA (multi-head latent attention), lo que indica una combinacion de atencion lineal y atencion latente. La cuantizacion BFP4 se aplica a KDA, MLA, la MLP densa, los expertos y la LM head, dejando el resto de tensores en bf16 o float32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable de esta variante es el esquema de empaquetado para Tensix: se aplican permutaciones especificas en `q_b_proj` y `kv_a_proj_with_mqa` de las capas 3, 7, 11, 15, 19 y 23 (conservando las primeras 128 y 512 filas respectivamente y reordenando las 64 filas finales en pares par/impar), de modo que las parejas rotatorias queden alineadas con el orden de empaquetado del NPU.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y codigo: no disponible de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; la evaluacion KL cubre texto en ingles y coreano (WikiText-2 y Wikipedia en coreano).
- Capacidad especial: cuantizacion BFP4 optimizada para NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal, ttnn y tt-forge.

## Casos de uso

- Inferencia en NPUs Tenstorrent Wormhole o Blackhole: el modelo esta empaquetado para ejecutarse en hardware Tensix, por lo que su uso principal es desplegar generacion de texto en aceleradores Tenstorrent en lugar de GPUs convencionales.
- Evaluacion de cuantizacion BFP4: util para investigar la degradacion de calidad de bfloat4_b frente a BF16, con una KL media de 0,0903 sobre 16.276 posiciones de texto en ingles y coreano.
- Prototipado de pipelines hibridos KDA/MLA: sirve para validar implementaciones de atencion lineal y atencion latente en entornos Tensix.
- Despliegue con huella reducida: la carpeta `bfp4/` empaquetada ocupa 4,794 GB, lo que facilita su distribucion en entornos con almacenamiento limitado.
- Integracion con Transformers: puede cargarse con `trust_remote_code=True`, Transformers 4.57.1 y flash-linear-attention 0.4.2, lo que permite reutilizar el codigo de modelado original.
- Verificacion de empaquetado: los scripts `pack_tensix.py` y `verify_grid.py` permiten comprobar la integridad de la disposicion de pesos antes de la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica proporcionada es la divergencia KL media frente a BF16: 0,0903 sobre 16.276 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta orientado a NPUs Tenstorrent, no a GPU.
- GPU recomendadas: no aplica; el destino son aceleradores Tenstorrent Tensix (Wormhole, Blackhole).
- Compatibilidad con GPU consumer: no disponible; el empaquetado BFP4 y las permutaciones de pesos estan pensados para Tensix.
- Opciones de despliegue: tt-metal, ttnn y tt-forge; la carga en Transformers requiere el codigo original con `trust_remote_code=True`, Transformers 4.57.1 y flash-linear-attention 0.4.2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Tensix-BFP4 | no disponible | no disponible | KL media 0,0903 frente a BF16 | MIT | Hugging Face (Xylolabs) |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas cuantizadas para Tensix | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles; la evaluacion KL solo cubre ingles y coreano.
- Restricciones de licencia: licencia MIT para los pesos; el archivo de modelado original conserva cabecera Apache-2.0 y los scripts propios tienen su propia licencia en `LICENSE-CODE`. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.
- Caveats para produccion: requiere el codigo de modelado original con `trust_remote_code=True`, Transformers 4.57.1 y flash-linear-attention 0.4.2; las dependencias CUDA/FLA del quickstart original son necesarias; el empaquetado exige aplicar permutaciones especificas en `q_b_proj` y `kv_a_proj_with_mqa` de las capas 3, 7, 11, 15, 19 y 23, y cualquier implementacion debe alinear sus parejas rotatorias con ese orden. El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tensix-BFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de scripts: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tensix-BFP4/blob/main/BENCHMARKS.md
