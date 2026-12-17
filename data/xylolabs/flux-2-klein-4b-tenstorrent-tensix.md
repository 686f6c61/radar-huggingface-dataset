# Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix

## Resumen

FLUX.2-klein-4B-Tenstorrent-Tensix es un paquete de componentes de pesos del modelo de difusion FLUX.2 klein 4B, redistribuido por Xylolabs para su uso en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo completo: contiene unicamente una seleccion de pesos del denoiser en bfloat16 dentro de la carpeta `denoiser-bf16/`, y omite el resto de operandos de condicionamiento y modulacion, el codificador de texto y el VAE. El modelo base es black-forest-labs/FLUX.2-klein-4B, un modelo de difusion de aproximadamente 4.000 millones de parametros orientado a tareas de imagen a imagen.

Su relevancia es de nicho: sirve como artefacto de despliegue para integrar FLUX.2 klein 4B en hardware NPU de Tenstorrent, no como modelo listo para inferencia autonoma. El repositorio ocupa 7,41 GB y se distribuye bajo licencia Apache 2.0, heredada de la release fijada de Black Forest Labs. Incluye un cargador en PyTorch (`load_components.py`) y metadatos de layout de tensores en `component.json` que la integracion debe respetar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (FLUX.2 klein), pesos parciales del denoiser |
| Parametros totales | 4B (modelo base FLUX.2 klein 4B); el paquete contiene solo pesos seleccionados del denoiser |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El paquete deriva de FLUX.2 klein 4B, un modelo de difusion de la familia FLUX.2 de Black Forest Labs con unos 4.000 millones de parametros, orientado a generacion y edicion de imagenes (pipeline `image-to-image`). Este repositorio no incluye el modelo completo: solo redistribuye pesos seleccionados del denoiser en BF16, preparados para NPU Tenstorrent Tensix (Wormhole y Blackhole). Se omiten los operandos restantes de condicionamiento y modulacion, el codificador de texto y el VAE, que deben aportarse desde la release original.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF, DPO u otras) en la documentacion proporcionada. La integracion requiere preservar los layouts de tensor registrados en `component.json` y suministrar los componentes de arquitectura y pipeline restantes. El cargador incluido (`load_components.py`) expone una funcion `iter_component` para recorrer tensores por nombre (por ejemplo, `ctx_emb`) e inspeccionar forma y dtype.

## Capacidades

- Generacion y edicion de imagenes (pipeline image-to-image) una vez completada la integracion con el resto de componentes del modelo base.
- Ejecucion sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante pesos en BF16.
- Carga e inspeccion de tensores del denoiser con PyTorch y safetensors mediante el script incluido.
- No incluye codificador de texto, VAE ni operandos de condicionamiento/modulacion: sin ellos no hay inferencia completa.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible (no es un modelo de lenguaje).
- Capacidades multilingues: no disponibles; el tag de idioma es unicamente ingles.

## Casos de uso

- Despliegue de FLUX.2 klein 4B en NPU Tenstorrent: usar estos pesos del denoiser junto con el codificador de texto, el VAE y los operandos de condicionamiento de la release original para ejecutar inferencia de imagen a imagen en Wormhole o Blackhole.
- Integracion en pipelines propios de PyTorch: cargar los tensores con `load_components.py` y `component.json` para montar el denoiser dentro de una implementacion personalizada que respete los layouts registrados.
- Edicion de imagenes en entornos con aceleradores Tensix: aprovechar el formato BF16 y la preparacion especifica para Tensix en flujos de retoque o transformacion de imagenes.
- Evaluacion de rendimiento en hardware Tenstorrent: comparar latencia y throughput del denoiser en NPU frente a GPU usando los mismos pesos en BF16.
- Investigacion sobre cuantizacion y formatos: el repositorio forma parte del ecosistema `tensix-bfp-gptq` de Xylolabs, util como base para experimentos de compresion y empaquetado de pesos para Tensix.
- Archivado reproducible de componentes: mantener una copia versionada (con `NOTICE` y `CODE_LICENSE`) de los pesos del denoiser para auditoria de licencia y trazabilidad respecto a la release de Black Forest Labs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 7,41 GB en BF16; la inferencia completa requiere ademas el codificador de texto, el VAE y los operandos omitidos, cuyo consumo no esta documentado.
- GPU recomendadas: no disponible; el destino declarado son NPU Tenstorrent Tensix (Wormhole y Blackhole), no GPU.
- Compatibilidad con GPU de consumo: no disponible; el paquete esta preparado para Tensix y no se documenta su uso en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: carga con PyTorch y safetensors mediante `load_components.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion parcial).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-Tenstorrent-Tensix (este) | 4B (base); solo pesos del denoiser | No disponible | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| black-forest-labs/FLUX.2-klein-4B | 4B | No disponible | No disponible | Apache 2.0 (segun la release fijada) | Hugging Face (modelo base completo) |
| Otras variantes de FLUX.2 klein | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete incompleto: faltan el codificador de texto, el VAE y los operandos de condicionamiento y modulacion; no es ejecutable por si solo.
- La integracion debe preservar los layouts de tensor de `component.json`; ignorarlos produce resultados incorrectos.
- Solo ingles como idioma declarado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo de difusion, los sesgos se manifiestan en el contenido de las imagenes generadas.
- Licencia Apache 2.0 heredada de la release de Black Forest Labs; consultar `NOTICE` y `CODE_LICENSE` para el alcance exacto del archivo y del cargador.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio sin descargas ni likes en el momento de la consulta y renombrado el 2026-11-27 (antes FLUX.2-klein-4B-Tenstorrent-Tensix-Components); verificar rutas al integrar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Repositorio del cargador (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
