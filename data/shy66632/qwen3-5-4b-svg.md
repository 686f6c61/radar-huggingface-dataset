# shy66632/Qwen3.5-4B-Svg

## Resumen

Qwen3.5-4B-Svg es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario shy66632 en Hugging Face. Su proposito es generar escenas SVG isometricas animadas a partir de una descripcion breve de escena, en chino o en ingles, devolviendo un unico documento `` autocontenido con animacion SMIL/CSS, sin scripts, imagenes ni enlaces externos, y con `viewBox="0 0 512 512"`.

El adaptador se ha entrenado mediante aprendizaje por refuerzo (RL) con prime-rl y perdida IPO, aplicando LoRA de rango 32 y alpha 64 sobre las proyecciones de atencion, Gated DeltaNet y MLP del modelo base. El repositorio ocupa unos 0,3 GB e incluye los pesos del adaptador (`adapter_model.safetensors`, ~260 MB), la configuracion PEFT y un video de demostracion.

Su relevancia radica en que demuestra un flujo de RL especializado y reproducible (verificadores de codigo, renderizado local con Playwright y juez VLM) para una tarea de generacion grafica estructurada, con una mejora de recompensa de validacion de 0,3235 a 0,9464 en 150 pasos sobre una unica A800 de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B (transformer con Gated DeltaNet en las proyecciones adaptadas) |
| Parametros totales | No disponible (adaptador LoRA r=32, alpha=64, ~260 MB; el modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | 10.240 tokens (segun el comando `--max-model-len 10240` de vLLM) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (`zh`) e ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); `adapter_config.json` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64, con dropout 0, aplicado sobre las proyecciones de atencion, Gated DeltaNet y MLP del modelo base Qwen/Qwen3.5-4B. El entrenamiento se realizo con RL usando prime-rl (commit `35fcb52`) junto con verifiers y perdida IPO, con tasa de aprendizaje constante de 1e-5, 150 pasos y 128 rollouts por paso (16 prompts x 8 respuestas), longitud maxima de completado de 8192 tokens, temperatura 1.0 y modo de pensamiento desactivado.

Los datos de entrenamiento consisten en 1.600 prompts (8 categorias x 200) mas 88 prompts de validacion; el conjunto de datos no se ha publicado. La funcion de recompensa combina verificadores de codigo (SVG valido y autocontenido), renderizado local con Playwright de 4 fotogramas, comprobacion de movimiento y un juez VLM local (el propio Qwen3.5-4B base) que puntua escena, objetos, isometria, composicion, figura y movimiento. El entrenamiento se ejecuto en una unica A800 de 80 GB durante 10 h 22 min, elevando la recompensa de validacion de 0,3235 (base) a 0,9464 (paso 150).

## Capacidades

- Generacion de documentos SVG animados y autocontenidos (SMIL/CSS) con `viewBox="0 0 512 512"`, sin scripts, imagenes ni enlaces externos.
- Generacion de escenas isometricas a partir de descripciones breves de escena.
- Soporte bilingue chino-ingles para los prompts de entrada.
- Control del modo de pensamiento mediante `chat_template_kwargs: {"enable_thinking": false}` (etiquetas think).
- Integracion con vLLM mediante `--enable-lora` y `--lora-modules`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni matematicas.

## Casos de uso

- Generacion de ilustraciones animadas para documentacion tecnica: el modelo produce SVG vectorial autocontenido que se puede incrustar directamente en paginas web o manuales sin dependencias externas.
- Creacion de iconos y escenas isometricas para interfaces: a partir de una descripcion breve en chino o ingles se obtiene un SVG con animacion CSS/SMIL listo para usar en un frontend.
- Prototipado rapido de escenas para videojuegos o visualizaciones: el formato isometrico y el `viewBox` fijo de 512x512 facilitan la integracion en lienzos o sprites.
- Automatizacion de contenido editorial: generacion de graficos animados para articulos o boletines a partir de prompts cortos, con salida vectorial escalable.
- Evaluacion de pipelines de RL para tareas creativas: el modelo sirve como referencia reproducible de un flujo prime-rl + verifiers + juez VLM aplicado a generacion de codigo grafico.
- Generacion de material didactico: escenas animadas para explicar conceptos (por ejemplo, un estanque con nenufares y ondas) en entornos educativos bilingues.
- Despliegue en servidores con vLLM: el adaptador se carga junto al modelo base con `--max-model-len 10240`, permitiendo servir la tarea especializada sin duplicar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la recompensa de validacion del entrenamiento:

| Metrica | Base | Paso 150 |
|---|---|---|
| Recompensa de validacion | 0,3235 | 0,9464 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa ~260 MB y se suma al modelo base Qwen3.5-4B, que debe cargarse completo.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una A800 de 80 GB.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM 0.32.0 con `--enable-lora --max-lora-rank 32 --lora-modules svg=shy66632/Qwen3.5-4B-Svg` y `--max-model-len 10240`. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (adaptadores LoRA especializados en generacion de SVG animado).

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible, por lo que el uso comercial queda sin aclarar.
- El conjunto de datos de entrenamiento no se ha publicado, lo que limita la reproducibilidad completa.
- El modelo solo admite chino e ingles como idiomas de entrada.
- La salida esta restringida a un unico documento SVG autocontenido con `viewBox="0 0 512 512"` y animacion SMIL/CSS, sin scripts ni recursos externos.
- El modo de pensamiento debe desactivarse explicitamente (`enable_thinking: false`) segun las instrucciones de uso.
- Riesgo de alucinacion en la generacion de SVG: la recompensa de validacion final es 0,9464, no 1,0, por lo que una parte de las salidas puede no superar los verificadores.
- No se documentan sesgos conocidos ni limitaciones adicionales de contexto.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/shy66632/Qwen3.5-4B-Svg
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Video de demostracion: https://huggingface.co/shy66632/Qwen3.5-4B-Svg/resolve/main/%E5%87%A0%E4%B8%AA%E4%BE%8B%E5%AD%90.mp4
- Repositorio GitHub mencionado en la model card: Qwen3.5-4B-Svg (archivos `训练经验.md` y `scripts/`); no se proporciona URL directa.
