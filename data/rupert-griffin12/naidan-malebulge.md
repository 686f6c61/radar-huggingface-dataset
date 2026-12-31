# Rupert-Griffin12/Naidan-MaleBulge

## Resumen

Naidan-MaleBulge es un LoRA de difusion de un solo archivo (formato `safetensors`, 234,7 MB) para generacion de imagenes texto-a-imagen, publicado por Rupert-Griffin12 en Hugging Face el 29 de diciembre de 2026. Se trata de un adaptador de bajo rango disenado para el checkpoint Krea 2 y orientado a un nicho muy concreto: la representacion del contorno del area genital cubierta por ropa en figuras masculinas adultas ficticias (calzoncillos, boxers, suspensorios, mallas de compresion, monos de lucha, pantalones deportivos).

El modelo resuelve un problema de control de estilo y anatomia en modelos de difusion: conseguir que la silueta bajo la tela sea coherente y se mantenga cubierta, mediante dos cabezas de entrenamiento diferenciadas (`erect bulge` y `soft bulge`) que se activan con el token `malebulge`. El entrenamiento se realizo con 122 pares de caption en Krea2, en chino e ingles, segun la model card del autor.

Es relevante ahora por su caracter de caso practico de fine-tuning de bajo coste (0,2 GB de repositorio, 12 descargas y 1 like en el momento de la consulta) y por su licencia no estandar `mitnc-1.0`, asi como por su marcado uso restringido a contenido para adultos. No es un modelo de lenguaje ni un modelo multimodal de proposito general: es un adaptador de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion texto-a-imagen Krea 2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | no especificado; el archivo se distribuye en precision de entrenamiento (safetensors), compatible con el checkpoint de destino en FP8 (`darkbeast3_krea2_fp8` en los ejemplos) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | `mitnc-1.0` (campo `license: other` con `license_name: mitnc-1.0`) |
| Formato de pesos | safetensors (archivo unico, `diffusion-single-file`, 234,7 MB) |

## Arquitectura y entrenamiento

El artefacto es un LoRA destinado a ComfyUI y compatible con la libreria `diffusion-single-file`, pensado para inyectarse sobre Krea 2 (los ejemplos del autor usan el checkpoint `darkbeast3_krea2_fp8`). El entrenamiento combina dos cabezas de caption diferenciadas en un mismo trigger, `malebulge`: una para el contorno rigido bajo la tela (`erect bulge`) y otra para el contorno blando o semierecto (`soft bulge`).

El conjunto de entrenamiento, segun la model card, consta de 122 pares de caption en Krea2 con el trigger comun `malebulge`, cubriendo prendas como calzoncillos, boxers, suspensorios, monos, ropa termica y banadores. No se documentan el numero de pasos, la tasa de aprendizaje, el tamano de batch ni el rango del LoRA. El autor advierte que los caption de entrenamiento no incluyeron LoRA de identidad, que no se debe pegar literalmente el TXT de entrenamiento en el CLIP y que los ajustes de peso recomendados son 0,55-0,65 en Dark Beast 3, con degradacion (el autor habla de "punches through fabric") a partir de 0,72. Un hallazgo practico documentado es que las negaciones en el prompt positivo ("dick is not showing", "no stains") provocan la aparicion de los elementos negados, por lo que deben ir solo en el prompt negativo.

## Capacidades

- Generacion texto-a-imagen fotorrealista de figuras masculinas adultas ficticias en composicion de cuerpo entero o parcial.
- Control de silueta bajo ropa mediante dos modos de trigger: `malebulge, erect bulge` y `malebulge, soft bulge`.
- Soporte de prendas especificas: calzoncillos, boxers, suspensorios, monos de lucha, mallas de compresion, ropa termica y banadores.
- Idiomas de prompt: chino e ingles.
- Compatibilidad con ComfyUI y con el pipeline `text-to-image`.
- Combinacion con otros LoRA (identidad, expresiones), aunque el autor recomienda no apilar LoRA de genitales expuestos.
- No dispone de tool calling, razonamiento multi-paso, modo de pensamiento ni capacidades de audio o video: es exclusivamente un adaptador de imagen.

## Casos de uso

- Generacion de ilustracion de personajes en proyectos de ficcion para adultos: permite describir la ropa, el corte y la postura de forma independiente y obtener una silueta coherente, gracias a los dos tokens de estado (`erect bulge` / `soft bulge`).
- Diseno de vestuario deportivo ficticio: los ejemplos del autor con mallas de compresion y monos demuestran que el LoRA es util para depurar la interaccion entre tejido elastico y contorno en ilustracion de referencia, siempre con figuras adultas.
- Creacion de contenido con control de encuadre en pipelines de ComfyUI: el archivo unico de 234,7 MB se carga como LoRA en una grafica de nodos y permite fijar pesos de 0,55-0,65 sin reentrenar el checkpoint base.
- Prototipado de prompts bilingues (chino/ingles): el modelo admite ambos idiomas y las plantillas de caption del autor sirven como referencia para evaluar la sensibilidad del modelo a la redaccion en positivo frente a la redaccion negativa.
- Investigacion sobre fine-tuning de bajo rango en modelos de difusion de imagen: con 122 pares de caption como conjunto, sirve como estudio de caso del efecto del sobreajuste de peso y de la inversion de negaciones en el prompt.
- Control de calidad automatico de prompts: el listado de combinaciones problematizadas por el autor (vaqueros con bragueta, sudaderas gris claro, suspensorios de malla) puede emplearse como conjunto de pruebas para validar la robustez del LoRA frente a prompts ambiguos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existe ninguna evaluacion cuantitativa de FID, CLIP score ni comparativas numericas con otros LoRA o modelos de difusion.

## Requisitos de hardware

- El LoRA ocupa 234,7 MB en disco, por lo que el consumo de VRAM viene determinado casi en su totalidad por el checkpoint base Krea 2 sobre el que se aplica, no por el adaptador; no se detalla el requisito de VRAM del checkpoint base en la informacion disponible.
- Los ejemplos del autor estan generados con `darkbeast3_krea2_fp8`, lo que indica que se ha probado en una configuracion con el modelo base en FP8.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) ni si cabe en GPU de consumo; "no disponible".
- Opciones de despliegue documentadas: ComfyUI mediante `diffusion-single-file`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles. Los parametros de muestra del autor son 28 pasos, CFG 1,35, sampler Euler con schedule simple.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rupert-Griffin12/Naidan-MaleBulge | LoRA para Krea 2 | 234,7 MB | zh, en | `mitnc-1.0` | Hugging Face, 12 descargas, 1 like |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos en la informacion proporcionada sobre otros LoRA del mismo nicho o del mismo autor para establecer una comparacion con numeros.

## Limitaciones y advertencias

- Contenido solo para adultos: la model card marca explicitamente `not-for-all-audiences` y prohibe el uso con menores; el propio etiquetado limita su distribucion y uso.
- Riesgo de representacion de genitales expuestos o manchas cuando se usan negaciones en el prompt positivo o pesos superiores a 0,72; el autor documenta que los pesos altos "punchen" la tela.
- Sensibilidad a prendas concretas: los vaqueros con bragueta, las sudaderas gris claro y los suspensorios de malla tienden a producir artefactos (parches color carne, agujeros), segun la model card.
- Sesgo y utilidad muy acotados: el LoRA esta entrenado con 122 pares de caption sobre un nicho concreto, sin evaluacion de sesgos demograficos ni de generalizacion a otros checkpoints.
- Licencia `mitnc-1.0`: es una licencia personalizada con texto enlazado en el repositorio; no se han detallado en la informacion disponible las restricciones exactas de uso comercial, por lo que debe leerse el archivo LICENSE antes de desplegar.
- No apto para produccion en entornos generalistas: no es un modelo de lenguaje y no ofrece razonamiento, codigo, vision ni tool calling.
- Existe riesgo de alucinacion visual en el sentido de generacion de anatomia inconsistente y de artefactos, aunque no en el sentido textual habitual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-MaleBulge
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-MaleBulge/resolve/main/malebulge--v3276948.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-MaleBulge/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-MaleBulge/blob/main/SHA256SUMS.txt
- Portfolio del autor (seccion para adultos): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Portfolio del autor (vestuario y accesorios): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature/mature-adultwear
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2898332
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3276948
- Ficha en Civitai: https://civitai.com/models/2898332?modelVersionId=3276948
