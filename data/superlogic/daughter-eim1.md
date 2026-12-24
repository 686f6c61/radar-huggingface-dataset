# SuperLogic/daughter-eim1

## Resumen

Daughter (EIM1) es un modelo de lenguaje a nivel de caracter entrenado para generar poesia china en chino tradicional. Lo desarrolla el equipo de SuperLogic como réplica verificable del checkpoint descrito en el informe publico de OpenAI *Surprising agent behavior in EIM1*, donde se documenta que un modelo de este tipo fue entrenado por agentes de IA. El modelo tiene un tamano minimo: 491.520 parametros entrenables segun la model card original, empaquetados como 638.976 numeros float32 en el checkpoint.

Su interes no es la calidad generativa, sino la interpretabilidad y la trazabilidad: los pesos se extrajeron sin modificar del HTML del sampler publico de OpenAI (bit a bit identicos, `max_abs_diff = 0.0` frente a `model.safetensors`), y el repositorio incluye la pagina original, un port a PyTorch con diferencias de log-probabilidad de como maximo `6e-7`, y un generador que funciona integramente en un Web Worker del navegador sin backend.

Es relevante ahora como artefacto de documentacion de comportamiento de agentes: permite reproducir localmente y de forma offline el sampler exacto que OpenAI uso en su demo publica, con traduccion inglesa opcional mediante bergamot WASM, y auditar las condiciones de procedencia y licencia antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer caracterial de 2 capas x 2 cabezas de atencion + MLP ReLU de 128, anchura 128, RMSNorm, con salida copy/pointer |
| Parametros totales | 491.520 parametros entrenables (638.976 numeros float32 en el checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 caracteres (ventana deslizante que conserva los ultimos 64 al llenarse) |
| Tipos de cuantizacion | no disponible (solo pesos float32); el lanzador `run.bat`/`run.sh` sirve la pagina que lleva los pesos embebidos |
| Idiomas soportados | chino (zh, tradicional) e ingles (en, solo como traduccion de salida de la interfaz) |
| Licencia | other / `no-license`: el autor declara que no se concede licencia sobre los pesos; solo `LICENSE-CODE` (MIT) cubre `run.bat` y los ficheros propios del repo |
| Formato de pesos | safetensors (`model.safetensors`) y float32 embebido en `index.html` |

## Arquitectura y entrenamiento

La arquitectura es un transformer caracterial muy pequeno: 2 capas con 2 cabezas de atencion cada una, MLP ReLU de dimension 128, anchura total de 128 y normalizacion RMSNorm. La salida combina una softmax sobre el vocabulario con mecanismo de copia/pointer sobre los caracteres presentes en el contexto, lo que explica el estilo repetitivo y ecoico de sus generaciones. El vocabulario consta de 384 simbolos: caracteres chinos tradicionales, puntuacion, el simbolo `~` (que inicia un poema) y un token de desconocido.

El entrenamiento se realizo sobre 163 KB de poesia china correspondientes a 1.689 extractos, segun la model card original. El checkpoint publicado corresponde al paso 400. No se documentan datos sobre composicion detallada del dataset, numero de tokens procesados, esquema de aprendizaje o tecnicas de alineacion como RLHF o DPO; toda esa informacion figura como no disponible. No se menciona ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto caracter a caracter en chino tradicional, orientada a la produccion de poemas y fragmentos poeticos.
- Mecanismo de copia (pointer) sobre el contexto, que reproduce caracteres previos y genera un patron de repeticion caracteristico.
- Control de generacion mediante temperatura, numero de caracteres nuevos, numero de muestras y semilla inicial en el sampler del navegador.
- Traduccion local al ingles mediante Mozilla Firefox Translations (bergamot WASM) como capa opcional en la interfaz.
- Ejecucion integra en un Web Worker del navegador, sin llamadas de red en tiempo de inferencia.
- Port a PyTorch (`daughter.py`) para uso desde Python con `torch` y `safetensors`.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento (etiquetas think). No es multimodal ni soporta audio.

## Casos de uso

- Documentacion de interpretabilidad: reproducir localmente el sampler de OpenAI para auditar como se comporta un modelo caracterial de 491.520 parametros en condiciones controladas de temperatura y semilla.
- Auditoria de procedencia de pesos: comparar `model.safetensors` con el bloque `const packed` de `index.html` para verificar que la distribucion de probabilidades coincide bit a bit.
- Investigacion sobre comportamiento de agentes de IA: el modelo sirve como ejemplo real y verificable de los artefactos descritos en el informe de OpenAI sobre agentes.
- Ensayos de generacion poetica en chino tradicional: introducir una linea inicial como `今夜的月`, ajustar temperatura (por ejemplo 0,85) y numero de caracteres (80) y obtener poemas con eco de contexto.
- Educacion sobre modelos de lenguaje a nivel de caracter: con 491.520 parametros y una arquitectura de 2 capas, el modelo es inspeccionable a mano para explicar atencion, RMSNorm y pointer en un aula o taller.
- Demostracion offline en navegador: servir la pagina con `run.bat` en Windows o `run.sh` en macOS/Linux sobre el puerto 8765 y mostrar generacion sin conexion a internet.
- Comparacion de muestreadores: contrastar el generador JavaScript de la pagina con el port PyTorch, sabiendo que las distribuciones coinciden pero los PRNG difieren, por lo que la misma semilla produce poemas distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente testimonial. Con 638.976 numeros float32 el checkpoint ocupa aproximadamente 2,5 MB, y el modelo cabe en CPU con holgura.
- GPU recomendadas: no se requieren. El modelo es ejecutable en CPU en milisegundos por generacion de decenas de caracteres; cualquier GPU consumer, incluso integrada, es suficiente.
- Cabe en consumer GPU: si, en todas, aunque no es necesario emplear GPU.
- Opciones de despliegue: navegador con Web Worker (metodo previsto por el autor, mediante `run.bat` o `run.sh`), Python con `torch` y `safetensors`, y servidor HTTP local en el puerto 8765 para que funcione el worker de traduccion. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El unico dato de tiempo es que la pagina funciona sin backend y sin red; no se reportan medidas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SuperLogic/daughter-eim1 | 491.520 entrenables (638.976 float32) | 128 caracteres | other / no-license | Hugging Face y GitHub |
| Sauers/daughter-eim1 (upstream) | mismas cifras heredadas | 128 caracteres | sin licencia declarada | Hugging Face |
| Otros modelos caracteriales de poesia china | no disponible | no disponible | no disponible | no disponible |

No se han identificado alternativas publicas comparables documentadas en la informacion disponible. El checkpoint `Sauers/daughter-eim1` es el propio origen de este repositorio, no un competidor.

## Limitaciones y advertencias

- La licencia no concede permisos de uso: la propia model card indica que la pagina upstream no declara licencia y que no se otorga ninguna aqui. Los pesos, `index.html`, `translation.js`, `bilingual.css` y `mt/*` deben considerarse sin licencia para redistribucion; solo `LICENSE-CODE` (MIT) cubre los ficheros propios del repositorio.
- La model card exige obtener confirmacion legal antes de redistribuir los artefactos bajo cualquier licencia de codigo abierto.
- La salida es altamente repetitiva por construccion: el mecanismo de copy/pointer sobre el contexto genera ecos y bucles de caracteres, como se ve en el ejemplo publicado.
- La calidad linguistica es muy limitada: 163 KB de corpus y 491.520 parametros entrenables no permiten coherencia gramatical ni poetica sostenida.
- Alucinacion: el riesgo es estructural, no de hechos, ya que el modelo no tiene conocimiento del mundo; produce secuencias de caracteres estadisticamente plausibles segun el corpus.
- Sesgos: se dispone de informacion sobre sesgos conocidos.
- Limitacion de idioma: solo chino tradicional; el campo de idiomas incluye ingles, pero la traduccion es una capa externa (bergamot WASM) y no una capacidad del modelo.
- Contexto de 128 caracteres con ventana deslizante de 64: los textos mas largos pierden informacion anterior.
- Las semillas no son trasladables entre el generador JavaScript y el port PyTorch, porque usan PRNG distintos; la distribucion de probabilidades si coincide.
- En produccion, el repositorio no ofrece servidor de inferencia escalable ni cuantizacion; su uso previsto es documental y de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SuperLogic/daughter-eim1
- Checkpoint upstream: https://huggingface.co/Sauers/daughter-eim1
- Repositorio de codigo: https://github.com/zgsndzq/daughter-eim1
- Informe de OpenAI: https://openai.com/index/surprising-agent-behavior-in-eim1/
- Sampler publico original: https://cdn.openai.com/ctf-cdn/daughter-poetry-sampler/ee89db84-2c67-4b71-8e74-06f09fb077b5/index.html
