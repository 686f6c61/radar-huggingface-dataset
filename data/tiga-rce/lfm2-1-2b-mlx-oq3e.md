# TiGa-RCE/LFM2-1.2B-MLX-oQ3e

## Resumen

LFM2-1.2B-MLX-oQ3e es una cuantizacion mixta del modelo LFM2 de 1.2B parametros, publicada por el usuario TiGa-RCE en Hugging Face. Se trata de un checkpoint convertido al formato MLX (el framework de Apple para inferencia en silicio Apple) mediante la herramienta oQ de oMLX v0.8.6rc1, que aplica cuantizacion de precision mixta por tensor. El resultado es un modelo de aproximadamente 0.518 GiB de pesos con un promedio efectivo de 3.801 bits por peso, lo que lo hace apto para ejecucion en memoria unificada de equipos Mac con recursos modestos.

El modelo base LFM2 es una arquitectura compacta orientada a dispositivos de borde (edge), pero la model card de esta publicacion no documenta detalles sobre su arquitectura interna, datos de entrenamiento ni capacidades. La ficha se centra, por tanto, en lo que si esta documentado: el esquema de cuantizacion y el empaquetado MLX.

La relevancia de esta publicacion es practica: demuestra un flujo de cuantizacion mixta que asigna 3 bits a la mayoria de tensores (80.7% de los pesos) y reserva 4, 5 y 6 bits para una fraccion minoritaria, presumiblemente las capas mas sensibles. Es un ejemplo de compresion agresiva con preservacion selectiva de precision, util para quienes despliegan modelos pequenos en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2; arquitectura interna no documentada en la model card) |
| Parametros totales | 1.170.340.608 (1.170B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3-bit (grupo 64), 4-bit, 5-bit, 6-bit y BF16 residual; promedio efectivo 3.801 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base LFM2 ni su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es el proceso de cuantizacion posterior: se aplico oQ (oMLX v0.8.6rc1) con precision mixta, distribuyendo los pesos logicos en cinco formatos de almacenamiento. El 80.726% de los pesos (0.945B) se almacena en affine 3-bit con grupo de 64, el 11.558% (0.135B) en 4-bit, el 4.749% (0.056B) en 5-bit, el 2.957% (0.035B) en 6-bit y un 0.011% residual en BF16.

El checkpoint fue re-cuantizado el 2026-12-09 con oMLX v0.8.6rc1, segun indica el aviso de la model card; versiones anteriores descargadas antes de esa fecha deberian reemplazarse. El almacenamiento total del modelo de lenguaje es de 0.556 GB (0.518 GiB), coherente con un repo de 0.6 GB.

## Capacidades

- No se documentan capacidades especificas en la model card (generacion de texto, razonamiento, codigo, matematicas o vision no estan descritas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint MLX de 0.518 GiB permite cargar el modelo en equipos Apple Silicon con 8 GB de RAM o menos, dejando margen para el contexto y el runtime de MLX.
- Prototipado rapido de aplicaciones de texto en entornos de desarrollo Apple: al ser un modelo de 1.2B cuantizado a ~3.8 bits, se puede iterar sobre prompts y flujos sin depender de GPU dedicada.
- Evaluacion de tecnicas de cuantizacion mixta: sirve como referencia para comparar el impacto de oQ frente a cuantizaciones uniformes de 4 bits en el mismo modelo base.
- Despliegue en dispositivos de borde con MLX: util para demos offline en portatiles Apple donde no hay conectividad ni acceso a servicios en la nube.
- Fines educativos: permite estudiar la distribucion de bits por tensor y el efecto del grupo de cuantizacion 64 en un checkpoint real.
- Pruebas de integracion con el ecosistema MLX (mlx-lm): valida pipelines de carga, tokenizacion e inferencia en un checkpoint cuantizado no uniforme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 0.52 GiB para los pesos en el formato cuantizado; el consumo real depende del contexto y del runtime MLX.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4) con memoria unificada; no esta pensado para GPU NVIDIA/AMD por el formato MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada; el checkpoint es de 0.6 GB en disco.
- Opciones de despliegue: MLX y mlx-lm; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversion de formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2-1.2B-MLX-oQ3e | 1.170B | no disponible | Mixta ~3.801 bits/peso | no disponible | MLX safetensors |
| LFM2-1.2B (base) | 1.2B (segun nombre) | no disponible | Original (precision completa) | no disponible | no disponible |
| Cuantizacion uniforme 4-bit del mismo modelo | 1.170B | no disponible | 4 bits/peso | no disponible | MLX safetensors |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion a 3.801 bits/peso promedio puede degradar la calidad respecto al modelo base en tareas sensibles; no se aportan metricas de degradacion.
- La licencia no esta declarada, por lo que no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base LFM2 antes de desplegarlo en produccion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma del modelo base en esta publicacion.
- El formato MLX limita el despliegue a hardware Apple; no es portable a otros runtimes sin conversion.
- El checkpoint fue re-cuantizado el 2026-12-09; copias anteriores pueden ser distintas y no estan soportadas.
- El repositorio no registra descargas ni interacciones, por lo que no hay validacion comunitaria del resultado de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/LFM2-1.2B-MLX-oQ3e
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
